import frappe

PARENT_CUSTOMER_GROUP = "All Customer Groups"

# These must be leaf groups (is_group = 0) because Customers link to them.
CUSTOMER_GROUPS = [
	"Individuals",
	"Professional Photographers",
	"Videographers",
	"Studios",
	"Event Teams",
	"Content Creators",
	"Students & Beginners",
	"Small Production Teams",
]


def create_clickzen_customer_groups(commit=True):
	"""Idempotently create the ClickZen customer groups as leaf groups."""
	_validate_prerequisites()

	result = {"created": [], "updated": [], "skipped": [], "failed": []}

	for group_name in CUSTOMER_GROUPS:
		if frappe.db.exists("Customer Group", group_name):
			_ensure_existing_group(group_name, result)
			continue

		doc = frappe.get_doc(
			{
				"doctype": "Customer Group",
				"customer_group_name": group_name,
				"parent_customer_group": PARENT_CUSTOMER_GROUP,
				"is_group": 0,
			}
		)
		doc.insert()
		if doc.name != group_name:
			frappe.throw(
				f"Customer Group was created as {doc.name}; expected {group_name}"
			)
		result["created"].append(group_name)

	if commit:
		frappe.db.commit()

	return result


def validate_clickzen_customer_groups():
	"""Validate the required ClickZen customer groups."""
	root = frappe.get_doc("Customer Group", PARENT_CUSTOMER_GROUP)
	root_check = {
		"exists": True,
		"is_group": bool(root.is_group),
		"is_root": not root.parent_customer_group,
	}

	results = []
	for group_name in CUSTOMER_GROUPS:
		if not frappe.db.exists("Customer Group", group_name):
			results.append(
				{"name": group_name, "valid": False, "reason": "Missing"}
			)
			continue

		doc = frappe.get_doc("Customer Group", group_name)
		checks = {
			"name_matches": doc.name == group_name,
			"parent_is_root": doc.parent_customer_group == PARENT_CUSTOMER_GROUP,
			"is_leaf": not bool(doc.is_group),
		}
		results.append(
			{
				"name": doc.name,
				"parent_customer_group": doc.parent_customer_group,
				"is_group": bool(doc.is_group),
				"checks": checks,
				"valid": all(checks.values()),
			}
		)

	return {
		"root": root_check,
		"expected_count": len(CUSTOMER_GROUPS),
		"all_valid": all(item["valid"] for item in results)
		and all(root_check.values()),
		"results": results,
	}


def _ensure_existing_group(group_name, result):
	doc = frappe.get_doc("Customer Group", group_name)
	if doc.is_group and frappe.db.exists(
		"Customer Group", {"parent_customer_group": group_name}
	):
		result["failed"].append(
			{
				"group": group_name,
				"error": "Existing group node has child groups; cannot convert to leaf",
			}
		)
		return

	changes = {}
	if doc.parent_customer_group != PARENT_CUSTOMER_GROUP:
		changes["parent_customer_group"] = PARENT_CUSTOMER_GROUP
	if doc.is_group:
		changes["is_group"] = 0

	if changes:
		doc.update(changes)
		doc.save()
		result["updated"].append({"name": group_name, "fields": sorted(changes)})
	else:
		result["skipped"].append(group_name)


def _validate_prerequisites():
	if not frappe.db.exists("Customer Group", PARENT_CUSTOMER_GROUP):
		frappe.throw(f"Root Customer Group {PARENT_CUSTOMER_GROUP} does not exist")

	if not frappe.db.get_value("Customer Group", PARENT_CUSTOMER_GROUP, "is_group"):
		frappe.throw(f"Customer Group {PARENT_CUSTOMER_GROUP} is not a group node")
