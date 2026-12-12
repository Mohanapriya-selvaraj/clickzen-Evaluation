import frappe

TERRITORY = "India"

CUSTOMERS = [
	{
		"customer_name": "Sakthi Photography Studio",
		"customer_group": "Professional Photographers",
		"customer_type": "Company",
	},
	{
		"customer_name": "VisionFrame Studios",
		"customer_group": "Studios",
		"customer_type": "Company",
	},
	{
		"customer_name": "PixelCraft Media",
		"customer_group": "Videographers",
		"customer_type": "Company",
	},
	{
		"customer_name": "EverMoments Events",
		"customer_group": "Event Teams",
		"customer_type": "Company",
	},
	{
		"customer_name": "CreateWave Media",
		"customer_group": "Content Creators",
		"customer_type": "Company",
	},
	{
		"customer_name": "LensLearner Academy",
		"customer_group": "Students & Beginners",
		"customer_type": "Company",
	},
	{
		"customer_name": "BrightFrame Productions",
		"customer_group": "Small Production Teams",
		"customer_type": "Company",
	},
	{
		"customer_name": "Rahul Kumar",
		"customer_group": "Individuals",
		"customer_type": "Individual",
	},
]


def create_clickzen_customers(commit=True):
	"""Idempotently create the ClickZen customer master records."""
	_validate_prerequisites()

	result = {"created": [], "skipped": [], "failed": []}

	for index, spec in enumerate(CUSTOMERS):
		customer_name = spec["customer_name"]
		if _existing_customer_name(customer_name):
			result["skipped"].append(customer_name)
			continue

		save_point = f"clickzen_customer_{index}"
		frappe.db.savepoint(save_point)
		try:
			doc = frappe.get_doc(
				{
					"doctype": "Customer",
					"customer_name": customer_name,
					"customer_group": spec["customer_group"],
					"customer_type": spec["customer_type"],
					"territory": TERRITORY,
				}
			)
			doc.insert()
			if doc.name != customer_name:
				frappe.throw(
					f"Customer was created as {doc.name}; expected {customer_name}"
				)
		except Exception as exc:
			frappe.db.rollback(save_point=save_point)
			result["failed"].append({"customer_name": customer_name, "error": str(exc)})
		else:
			frappe.db.release_savepoint(save_point)
			result["created"].append(customer_name)

	if commit:
		frappe.db.commit()

	return result


def validate_clickzen_customers():
	"""Validate the expected ClickZen customer master records."""
	results = []
	for spec in CUSTOMERS:
		customer_name = spec["customer_name"]
		existing = frappe.get_all(
			"Customer",
			filters={"customer_name": customer_name},
			fields=["name", "customer_name", "customer_group", "customer_type", "territory"],
		)

		if not existing:
			results.append(
				{"customer_name": customer_name, "valid": False, "reason": "Missing"}
			)
			continue

		if len(existing) > 1:
			results.append(
				{
					"customer_name": customer_name,
					"valid": False,
					"reason": f"Duplicate records found: {[row['name'] for row in existing]}",
				}
			)
			continue

		doc = frappe.get_doc("Customer", existing[0]["name"])
		checks = {
			"customer_name_matches": doc.customer_name == customer_name,
			"customer_group_matches": doc.customer_group == spec["customer_group"],
			"customer_type_matches": doc.customer_type == spec["customer_type"],
			"territory_india": doc.territory == TERRITORY,
			"not_duplicated": len(existing) == 1,
		}
		results.append(
			{
				"name": doc.name,
				"customer_name": doc.customer_name,
				"customer_group": doc.customer_group,
				"customer_type": doc.customer_type,
				"territory": doc.territory,
				"checks": checks,
				"valid": all(checks.values()),
			}
		)

	existing_count = sum(
		1 for spec in CUSTOMERS if _existing_customer_name(spec["customer_name"])
	)

	return {
		"expected_count": len(CUSTOMERS),
		"existing_count": existing_count,
		"all_valid": all(result["valid"] for result in results),
		"results": results,
	}


def _existing_customer_name(customer_name):
	return frappe.db.get_value("Customer", {"customer_name": customer_name}, "name")


def _validate_prerequisites():
	for customer_group in {spec["customer_group"] for spec in CUSTOMERS}:
		if not frappe.db.exists("Customer Group", customer_group):
			frappe.throw(f"Customer Group {customer_group} does not exist")

		if frappe.db.get_value("Customer Group", customer_group, "is_group"):
			frappe.throw(
				f"Customer Group {customer_group} is a group; a leaf group is required"
			)

	if not frappe.db.exists("Territory", TERRITORY):
		frappe.throw(f"Territory {TERRITORY} does not exist")

	if frappe.db.get_value("Territory", TERRITORY, "is_group"):
		frappe.throw(f"Territory {TERRITORY} is a group; a leaf territory is required")
