import frappe

PARENT_ITEM_GROUP = "All Item Groups"

ITEM_GROUPS = [
	"Cameras",
	"Lenses",
	"Camera Accessories",
	"Rental Equipment",
	"Raw Material",
	"Packaging Material",
	"Manufactured Products",
]


def create_clickzen_item_groups(commit=True):
	"""Idempotently create and verify the ClickZen item groups."""
	if not frappe.db.exists("Item Group", PARENT_ITEM_GROUP):
		frappe.throw(f"Root Item Group {PARENT_ITEM_GROUP} does not exist")

	result = {"created": [], "updated": [], "skipped": []}

	for item_group_name in ITEM_GROUPS:
		_existing = frappe.db.exists("Item Group", item_group_name)
		if _existing:
			doc = frappe.get_doc("Item Group", item_group_name)
			changes = {}
			if doc.parent_item_group != PARENT_ITEM_GROUP:
				changes["parent_item_group"] = PARENT_ITEM_GROUP
			if not doc.is_group:
				changes["is_group"] = 1

			if changes:
				doc.update(changes)
				doc.save()
				result["updated"].append({"name": item_group_name, "fields": sorted(changes)})
			else:
				result["skipped"].append(item_group_name)
			continue

		doc = frappe.get_doc(
			{
				"doctype": "Item Group",
				"item_group_name": item_group_name,
				"parent_item_group": PARENT_ITEM_GROUP,
				"is_group": 1,
			}
		)
		doc.insert()
		result["created"].append(doc.name)

	if commit:
		frappe.db.commit()

	return result


def validate_clickzen_item_groups():
	"""Validate the expected ClickZen item groups."""
	results = []
	for item_group_name in ITEM_GROUPS:
		if not frappe.db.exists("Item Group", item_group_name):
			results.append({"name": item_group_name, "valid": False, "reason": "Missing"})
			continue

		doc = frappe.get_doc("Item Group", item_group_name)
		checks = {
			"parent_matches": doc.parent_item_group == PARENT_ITEM_GROUP,
			"is_group": bool(doc.is_group),
		}
		results.append(
			{
				"name": item_group_name,
				"parent_item_group": doc.parent_item_group,
				"is_group": bool(doc.is_group),
				"checks": checks,
				"valid": all(checks.values()),
			}
		)

	existing = [name for name in ITEM_GROUPS if frappe.db.exists("Item Group", name)]
	return {
		"expected_count": len(ITEM_GROUPS),
		"actual_count": len(existing),
		"all_valid": all(result["valid"] for result in results),
		"results": results,
	}
