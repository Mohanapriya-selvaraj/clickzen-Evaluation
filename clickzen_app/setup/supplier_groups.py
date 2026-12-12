import frappe

PARENT_SUPPLIER_GROUP = "All Supplier Groups"

# In ERPNext, suppliers link to leaf Supplier Groups (is_group = 0).
# A group node (is_group = 1) only holds child groups and cannot be
# assigned to a Supplier.
SUPPLIER_GROUPS = [
	"Equipment Suppliers",
	"Cleaning & Packaging Suppliers",
]

SUPPLIER_GROUP_MAP = {
	"Equipment Suppliers": [
		"Canon India Pvt. Ltd.",
		"Sigma India Pvt. Ltd.",
		"Nikon India Pvt. Ltd.",
		"Sony India Pvt. Ltd.",
	],
	"Cleaning & Packaging Suppliers": [
		"CleanPro Equipment Pvt. Ltd.",
		"GearBox Packaging Supplies Pvt. Ltd.",
	],
}


def create_clickzen_supplier_groups(commit=True):
	"""Idempotently create the ClickZen supplier groups and assign suppliers."""
	_validate_prerequisites()

	result = {
		"groups_created": [],
		"groups_updated": [],
		"groups_skipped": [],
		"suppliers_updated": [],
		"suppliers_skipped": [],
		"failed": [],
	}

	for group_name in SUPPLIER_GROUPS:
		_ensure_supplier_group(group_name, result)

	for group_name, supplier_names in SUPPLIER_GROUP_MAP.items():
		for supplier_name in supplier_names:
			_assign_supplier_group(supplier_name, group_name, result)

	if commit:
		frappe.db.commit()

	return result


def validate_clickzen_supplier_groups():
	"""Validate the ClickZen supplier groups and supplier assignments."""
	root = frappe.get_doc("Supplier Group", PARENT_SUPPLIER_GROUP)
	root_check = {
		"exists": True,
		"is_group": bool(root.is_group),
		"is_root": not root.parent_supplier_group,
	}

	group_results = []
	for group_name in SUPPLIER_GROUPS:
		if not frappe.db.exists("Supplier Group", group_name):
			group_results.append(
				{"name": group_name, "valid": False, "reason": "Missing"}
			)
			continue

		doc = frappe.get_doc("Supplier Group", group_name)
		checks = {
			"parent_is_root": doc.parent_supplier_group == PARENT_SUPPLIER_GROUP,
			"is_leaf": not bool(doc.is_group),
		}
		group_results.append(
			{
				"name": doc.name,
				"parent_supplier_group": doc.parent_supplier_group,
				"is_group": bool(doc.is_group),
				"checks": checks,
				"valid": all(checks.values()),
			}
		)

	supplier_results = []
	for group_name, supplier_names in SUPPLIER_GROUP_MAP.items():
		for supplier_name in supplier_names:
			name = frappe.db.get_value(
				"Supplier", {"supplier_name": supplier_name}, "name"
			)
			if not name:
				supplier_results.append(
					{"supplier_name": supplier_name, "valid": False, "reason": "Missing"}
				)
				continue

			doc = frappe.get_doc("Supplier", name)
			matches = frappe.get_all(
				"Supplier", filters={"supplier_name": supplier_name}, pluck="name"
			)
			checks = {
				"supplier_group_matches": doc.supplier_group == group_name,
				"not_duplicated": len(matches) == 1,
			}
			supplier_results.append(
				{
					"name": doc.name,
					"supplier_name": doc.supplier_name,
					"supplier_group": doc.supplier_group,
					"checks": checks,
					"valid": all(checks.values()),
				}
			)

	return {
		"root": root_check,
		"group_count": len(SUPPLIER_GROUPS),
		"groups": group_results,
		"suppliers": supplier_results,
		"all_valid": all(item["valid"] for item in group_results)
		and all(item["valid"] for item in supplier_results)
		and all(root_check.values()),
	}


def _ensure_supplier_group(group_name, result):
	if frappe.db.exists("Supplier Group", group_name):
		doc = frappe.get_doc("Supplier Group", group_name)
		if doc.is_group and frappe.db.exists(
			"Supplier Group", {"parent_supplier_group": group_name}
		):
			result["failed"].append(
				{
					"group": group_name,
					"error": "Existing group node has child groups; cannot convert to leaf",
				}
			)
			return

		changes = {}
		if doc.parent_supplier_group != PARENT_SUPPLIER_GROUP:
			changes["parent_supplier_group"] = PARENT_SUPPLIER_GROUP
		if doc.is_group:
			changes["is_group"] = 0

		if changes:
			doc.update(changes)
			doc.save()
			result["groups_updated"].append(
				{"name": group_name, "fields": sorted(changes)}
			)
		else:
			result["groups_skipped"].append(group_name)
		return

	doc = frappe.get_doc(
		{
			"doctype": "Supplier Group",
			"supplier_group_name": group_name,
			"parent_supplier_group": PARENT_SUPPLIER_GROUP,
			"is_group": 0,
		}
	)
	doc.insert()
	if doc.name != group_name:
		frappe.throw(
			f"Supplier Group was created as {doc.name}; expected {group_name}"
		)
	result["groups_created"].append(group_name)


def _assign_supplier_group(supplier_name, group_name, result):
	name = frappe.db.get_value("Supplier", {"supplier_name": supplier_name}, "name")
	if not name:
		result["failed"].append(
			{"supplier": supplier_name, "error": "Supplier does not exist"}
		)
		return

	doc = frappe.get_doc("Supplier", name)
	if doc.supplier_group == group_name:
		result["suppliers_skipped"].append(supplier_name)
		return

	doc.supplier_group = group_name
	doc.save()
	result["suppliers_updated"].append(
		{"supplier": supplier_name, "supplier_group": group_name}
	)


def _validate_prerequisites():
	if not frappe.db.exists("Supplier Group", PARENT_SUPPLIER_GROUP):
		frappe.throw(f"Root Supplier Group {PARENT_SUPPLIER_GROUP} does not exist")

	for group_name in SUPPLIER_GROUPS:
		if group_name == PARENT_SUPPLIER_GROUP:
			frappe.throw(f"Cannot overwrite root Supplier Group {PARENT_SUPPLIER_GROUP}")
