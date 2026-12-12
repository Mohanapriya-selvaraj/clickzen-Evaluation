import frappe

COMPANY = "ClickZen"

PARENT_WAREHOUSE_NAME = "All Warehouses"
PARENT_WAREHOUSE = f"{PARENT_WAREHOUSE_NAME} - CZ"

WAREHOUSES = [
	{"warehouse_name": "Stores", "is_group": 0},
	{"warehouse_name": "Rental Equipment", "is_group": 0},
	{"warehouse_name": "Raw Material Store", "is_group": 0},
	{"warehouse_name": "Work In Progress", "is_group": 0},
	{"warehouse_name": "Finished Goods", "is_group": 0},
	{"warehouse_name": "Quality Hold", "is_group": 0},
	{"warehouse_name": "Goods In Transit", "is_group": 0},
]


def create_clickzen_warehouses(commit=True):
	"""Idempotently create the ClickZen warehouse hierarchy."""
	_validate_company()

	result = {"created": [], "skipped": [], "parent": None}

	parent_created = _ensure_warehouse(
		warehouse_name=PARENT_WAREHOUSE_NAME,
		is_group=1,
		parent_warehouse=None,
		result=result,
	)
	result["parent"] = {"name": PARENT_WAREHOUSE, "created": parent_created}

	for warehouse in WAREHOUSES:
		_ensure_warehouse(
			warehouse_name=warehouse["warehouse_name"],
			is_group=warehouse["is_group"],
			parent_warehouse=PARENT_WAREHOUSE,
			result=result,
		)

	if commit:
		frappe.db.commit()

	return result


def validate_clickzen_warehouses():
	"""Validate the expected ClickZen warehouse hierarchy."""
	expected = [
		{
			"name": PARENT_WAREHOUSE,
			"company": COMPANY,
			"is_group": 1,
			"parent_warehouse": None,
		}
	]
	expected.extend(
		{
			"name": f"{warehouse['warehouse_name']} - CZ",
			"company": COMPANY,
			"is_group": warehouse["is_group"],
			"parent_warehouse": PARENT_WAREHOUSE,
		}
		for warehouse in WAREHOUSES
	)

	results = []
	for item in expected:
		if not frappe.db.exists("Warehouse", item["name"]):
			results.append({"name": item["name"], "valid": False, "reason": "Missing"})
			continue

		doc = frappe.get_doc("Warehouse", item["name"])
		checks = {
			"company_matches": doc.company == item["company"],
			"is_group_matches": bool(doc.is_group) == bool(item["is_group"]),
			"parent_matches": doc.parent_warehouse == item["parent_warehouse"],
			"not_disabled": not bool(doc.disabled),
		}
		results.append(
			{
				"name": item["name"],
				"is_group": bool(doc.is_group),
				"parent_warehouse": doc.parent_warehouse,
				"company": doc.company,
				"checks": checks,
				"valid": all(checks.values()),
			}
		)

	return {
		"expected_count": len(expected),
		"warehouse_count": frappe.db.count("Warehouse"),
		"all_valid": all(result["valid"] for result in results),
		"results": results,
	}


def _ensure_warehouse(warehouse_name, is_group, parent_warehouse, result):
	name = _warehouse_name(warehouse_name)
	if frappe.db.exists("Warehouse", name):
		result["skipped"].append(name)
		return False

	doc = frappe.get_doc(
		{
			"doctype": "Warehouse",
			"warehouse_name": warehouse_name,
			"company": COMPANY,
			"is_group": is_group,
			"parent_warehouse": parent_warehouse,
		}
	)
	doc.insert()

	if doc.name != name:
		frappe.throw(f"Warehouse was created as {doc.name}; expected {name}")

	result["created"].append(name)
	return True


def _validate_company():
	if not frappe.db.exists("Company", COMPANY):
		frappe.throw(f"Company {COMPANY} does not exist")

	abbr = frappe.get_cached_value("Company", COMPANY, "abbr")
	if abbr != "CZ":
		frappe.throw(f"Company {COMPANY} abbreviation must be CZ, found {abbr}")


def _warehouse_name(warehouse_name):
	return f"{warehouse_name} - CZ"
