import frappe

COMPANY = "ClickZen"

PRICE_LISTS = [
	{
		"price_list_name": "Standard Selling",
		"selling": 1,
		"buying": 0,
	},
	{
		"price_list_name": "Standard Buying",
		"selling": 0,
		"buying": 1,
	},
	{
		"price_list_name": "Rental Selling",
		"selling": 1,
		"buying": 0,
	},
]


def create_clickzen_price_lists(commit=True):
	"""Idempotently create the ClickZen price lists using the company currency."""
	currency = _company_currency()

	result = {"currency": currency, "created": [], "skipped": [], "failed": []}

	for index, spec in enumerate(PRICE_LISTS):
		price_list_name = spec["price_list_name"]
		if frappe.db.exists("Price List", price_list_name):
			result["skipped"].append(price_list_name)
			continue

		save_point = f"clickzen_price_list_{index}"
		frappe.db.savepoint(save_point)
		try:
			doc = frappe.get_doc(
				{
					"doctype": "Price List",
					"price_list_name": price_list_name,
					"currency": currency,
					"selling": spec["selling"],
					"buying": spec["buying"],
					"enabled": 1,
				}
			)
			doc.insert()
			if doc.name != price_list_name:
				frappe.throw(
					f"Price List was created as {doc.name}; expected {price_list_name}"
				)
		except Exception as exc:
			frappe.db.rollback(save_point=save_point)
			result["failed"].append({"price_list_name": price_list_name, "error": str(exc)})
		else:
			frappe.db.release_savepoint(save_point)
			result["created"].append(price_list_name)

	if commit:
		frappe.db.commit()

	return result


def validate_clickzen_price_lists():
	"""Validate the required ClickZen price lists and their flags."""
	currency = _company_currency()
	results = []

	for spec in PRICE_LISTS:
		price_list_name = spec["price_list_name"]
		if not frappe.db.exists("Price List", price_list_name):
			results.append(
				{"name": price_list_name, "valid": False, "reason": "Missing"}
			)
			continue

		doc = frappe.get_doc("Price List", price_list_name)
		checks = {
			"selling_matches": bool(doc.selling) == bool(spec["selling"]),
			"buying_matches": bool(doc.buying) == bool(spec["buying"]),
			"currency_is_company_currency": doc.currency == currency,
			"applicable_for_a_side": bool(doc.selling) or bool(doc.buying),
			"enabled": bool(doc.enabled),
		}
		results.append(
			{
				"name": doc.name,
				"price_list_name": doc.price_list_name,
				"currency": doc.currency,
				"selling": bool(doc.selling),
				"buying": bool(doc.buying),
				"enabled": bool(doc.enabled),
				"checks": checks,
				"valid": all(checks.values()),
			}
		)

	return {
		"company_currency": currency,
		"expected_count": len(PRICE_LISTS),
		"all_valid": all(result["valid"] for result in results),
		"item_price_count": frappe.db.count("Item Price"),
		"results": results,
	}


def _company_currency():
	currency = frappe.db.get_value("Company", COMPANY, "default_currency")
	if not currency:
		frappe.throw(f"Company {COMPANY} has no default currency configured")

	if not frappe.db.exists("Currency", currency):
		frappe.throw(f"Currency {currency} does not exist")

	if not frappe.db.get_value("Currency", currency, "enabled"):
		frappe.throw(f"Currency {currency} is not enabled")

	return currency
