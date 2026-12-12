import frappe

SUPPLIER_TYPE = "Company"

# Supplier groups are leaf Supplier Groups created by
# clickzen_app.setup.supplier_groups (run that setup first).
SUPPLIERS = [
	{
		"supplier_name": "Canon India Pvt. Ltd.",
		"supplier_group": "Equipment Suppliers",
	},
	{
		"supplier_name": "Sigma India Pvt. Ltd.",
		"supplier_group": "Equipment Suppliers",
	},
	{
		"supplier_name": "Nikon India Pvt. Ltd.",
		"supplier_group": "Equipment Suppliers",
	},
	{
		"supplier_name": "Sony India Pvt. Ltd.",
		"supplier_group": "Equipment Suppliers",
	},
	{
		"supplier_name": "CleanPro Equipment Pvt. Ltd.",
		"supplier_group": "Cleaning & Packaging Suppliers",
	},
	{
		"supplier_name": "GearBox Packaging Supplies Pvt. Ltd.",
		"supplier_group": "Cleaning & Packaging Suppliers",
	},
]


def create_clickzen_suppliers(commit=True):
	"""Idempotently create and verify the ClickZen supplier master records."""
	_validate_prerequisites()

	result = {"created": [], "skipped": [], "failed": []}

	for index, spec in enumerate(SUPPLIERS):
		supplier_name = spec["supplier_name"]
		if _existing_supplier_name(supplier_name):
			result["skipped"].append(supplier_name)
			continue

		save_point = f"clickzen_supplier_{index}"
		frappe.db.savepoint(save_point)
		try:
			doc = frappe.get_doc(
				{
					"doctype": "Supplier",
					"supplier_name": supplier_name,
					"supplier_type": SUPPLIER_TYPE,
					"supplier_group": spec["supplier_group"],
				}
			)
			doc.insert()
			if doc.name != supplier_name:
				frappe.throw(
					f"Supplier was created as {doc.name}; expected {supplier_name}"
				)
		except Exception as exc:
			frappe.db.rollback(save_point=save_point)
			result["failed"].append({"supplier_name": supplier_name, "error": str(exc)})
		else:
			frappe.db.release_savepoint(save_point)
			result["created"].append(supplier_name)

	if commit:
		frappe.db.commit()

	return result


def validate_clickzen_suppliers():
	"""Validate the expected ClickZen supplier master records."""
	results = []
	for spec in SUPPLIERS:
		supplier_name = spec["supplier_name"]
		existing = frappe.get_all(
			"Supplier",
			filters={"supplier_name": supplier_name},
			fields=["name", "supplier_name", "supplier_type", "supplier_group", "disabled"],
		)

		if not existing:
			results.append(
				{"supplier_name": supplier_name, "valid": False, "reason": "Missing"}
			)
			continue

		if len(existing) > 1:
			results.append(
				{
					"supplier_name": supplier_name,
					"valid": False,
					"reason": f"Duplicate records found: {[row['name'] for row in existing]}",
				}
			)
			continue

		doc = frappe.get_doc("Supplier", existing[0]["name"])
		group_is_leaf = False
		if doc.supplier_group:
			group_is_leaf = not bool(
				frappe.db.get_value("Supplier Group", doc.supplier_group, "is_group")
			)

		checks = {
			"supplier_name_matches": doc.supplier_name == supplier_name,
			"supplier_type_company": doc.supplier_type == SUPPLIER_TYPE,
			"supplier_group_matches": doc.supplier_group == spec["supplier_group"],
			"supplier_group_is_leaf": group_is_leaf,
			"not_duplicated": len(existing) == 1,
		}
		results.append(
			{
				"name": doc.name,
				"supplier_name": doc.supplier_name,
				"supplier_type": doc.supplier_type,
				"supplier_group": doc.supplier_group,
				"disabled": bool(doc.disabled),
				"checks": checks,
				"valid": all(checks.values()),
			}
		)

	existing_count = sum(
		1 for spec in SUPPLIERS if _existing_supplier_name(spec["supplier_name"])
	)

	return {
		"expected_count": len(SUPPLIERS),
		"existing_count": existing_count,
		"all_valid": all(result["valid"] for result in results),
		"results": results,
	}


def _existing_supplier_name(supplier_name):
	return frappe.db.get_value("Supplier", {"supplier_name": supplier_name}, "name")


def _validate_prerequisites():
	for supplier_group in {spec["supplier_group"] for spec in SUPPLIERS}:
		if not frappe.db.exists("Supplier Group", supplier_group):
			frappe.throw(f"Supplier Group {supplier_group} does not exist")

		if frappe.db.get_value("Supplier Group", supplier_group, "is_group"):
			frappe.throw(
				f"Supplier Group {supplier_group} is a group; a leaf group is required"
			)
