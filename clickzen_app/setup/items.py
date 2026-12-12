import frappe

STOCK_UOM = "Nos"

ITEMS = [
	{
		"item_code": "AUDIO-EQUIPMENT",
		"item_name": "Audio Equipment",
		"item_group": "Camera Accessories",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "AUD-.#####",
	},
	{
		"item_code": "CAM-BATTERY",
		"item_name": "Camera Battery",
		"item_group": "Camera Accessories",
		"is_sales_item": True,
		"is_purchase_item": True,
		"has_serial_no": False,
	},
	{
		"item_code": "CAMERA-BAG",
		"item_name": "Camera Bag",
		"item_group": "Camera Accessories",
		"is_sales_item": True,
		"is_purchase_item": True,
		"has_serial_no": False,
	},
	{
		"item_code": "CAMERA-STRAP",
		"item_name": "Camera Strap",
		"item_group": "Camera Accessories",
		"is_sales_item": True,
		"is_purchase_item": True,
		"has_serial_no": False,
	},
	{
		"item_code": "GIMBAL",
		"item_name": "Gimbal",
		"item_group": "Camera Accessories",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "GIM-.#####",
	},
	{
		"item_code": "LIGHTING-EQUIPMENT",
		"item_name": "Lighting Equipment",
		"item_group": "Camera Accessories",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "LIGHT-.#####",
	},
	{
		"item_code": "MEMORY-CARD",
		"item_name": "Memory Card",
		"item_group": "Camera Accessories",
		"is_sales_item": True,
		"is_purchase_item": True,
		"has_serial_no": False,
	},
	{
		"item_code": "TRIPOD",
		"item_name": "Tripod",
		"item_group": "Camera Accessories",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "TRI-.#####",
	},
	{
		"item_code": "ACTION-CAMERA",
		"item_name": "Action Camera",
		"item_group": "Cameras",
		"is_sales_item": True,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "ACT-.#####",
	},
	{
		"item_code": "CINEMA-CAMERA",
		"item_name": "Cinema Camera",
		"item_group": "Cameras",
		"is_sales_item": True,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "CIN-.#####",
	},
	{
		"item_code": "COMPACT-CAMERA",
		"item_name": "Compact Camera",
		"item_group": "Cameras",
		"is_sales_item": True,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "COM-.#####",
	},
	{
		"item_code": "DSLR-CAMERA",
		"item_name": "DSLR Camera",
		"item_group": "Cameras",
		"is_sales_item": True,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "DSLR-.#####",
	},
	{
		"item_code": "MIRRORLESS-CAMERA",
		"item_name": "Mirrorless Camera",
		"item_group": "Cameras",
		"is_sales_item": True,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "MC-.#####",
	},
	{
		"item_code": "LENS-24-70MM",
		"item_name": "24-70mm Zoom Lens",
		"item_group": "Lenses",
		"is_sales_item": True,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "L2470-.#####",
	},
	{
		"item_code": "LENS-50MM-PRIME",
		"item_name": "50mm Prime Lens",
		"item_group": "Lenses",
		"is_sales_item": True,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "L50-.#####",
	},
	{
		"item_code": "CAMERA-CLEANING-KIT",
		"item_name": "Camera Cleaning Kit",
		"item_group": "Manufactured Products",
		"is_sales_item": True,
		"is_purchase_item": False,
		"has_serial_no": False,
	},
	{
		"item_code": "PHOTOGRAPHY-STARTER-KIT",
		"item_name": "Photography Starter Kit",
		"item_group": "Manufactured Products",
		"is_sales_item": True,
		"is_purchase_item": False,
		"has_serial_no": False,
	},
	{
		"item_code": "AIR-BLOWER",
		"item_name": "Air Blower",
		"item_group": "Raw Material",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": False,
	},
	{
		"item_code": "CLEANING-BRUSH",
		"item_name": "Cleaning Brush",
		"item_group": "Raw Material",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": False,
	},
	{
		"item_code": "CLEANING-SOLUTION",
		"item_name": "Cleaning Solution",
		"item_group": "Raw Material",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": False,
	},
	{
		"item_code": "MICROFIBER-CLOTH",
		"item_name": "Microfiber Cloth",
		"item_group": "Raw Material",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": False,
	},
	{
		"item_code": "CLEANING KIT – BOX",
		"item_name": "Cleaning Kit Box",
		"item_group": "Packaging Material",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": False,
	},
	{
		"item_code": "ACTION-CAMERA-RENT",
		"item_name": "Rental Action Camera",
		"item_group": "Rental Equipment",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "ACT-RENT-.#####",
	},
	{
		"item_code": "AUDIO-EQUIPMENT-RENT",
		"item_name": "Rental Audio Equipment",
		"item_group": "Rental Equipment",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "AUD-RENT-.#####",
	},
	{
		"item_code": "CINEMA-CAMERA-RENT",
		"item_name": "Rental Cinema Camera",
		"item_group": "Rental Equipment",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "CIN-RENT-.#####",
	},
	{
		"item_code": "DSLR-CAMERA-RENT",
		"item_name": "Rental DSLR Camera",
		"item_group": "Rental Equipment",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "DSLR-RENT-.#####",
	},
	{
		"item_code": "GIMBAL-RENT",
		"item_name": "Rental Gimbal",
		"item_group": "Rental Equipment",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "GIM-RENT-.#####",
	},
	{
		"item_code": "LIGHTING-EQUIPMENT-RENT",
		"item_name": "Rental Lighting Equipment",
		"item_group": "Rental Equipment",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "LIGHT-RENT-.#####",
	},
	{
		"item_code": "MIRRORLESS-CAMERA-RENT",
		"item_name": "Rental Mirrorless Camera",
		"item_group": "Rental Equipment",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "MC-RENT-.#####",
	},
	{
		"item_code": "TRIPOD-RENT",
		"item_name": "Rental Tripod",
		"item_group": "Rental Equipment",
		"is_sales_item": False,
		"is_purchase_item": True,
		"has_serial_no": True,
		"serial_no_series": "TRI-RENT-.#####",
	},
]


def create_clickzen_items(commit=True):
	"""Idempotently create the ClickZen item master records."""
	_validate_prerequisites()

	result = {"created": [], "skipped": [], "failed": [], "settings_changed": []}

	_ensure_serial_and_batch_enabled(result)

	for index, spec in enumerate(ITEMS):
		item_code = spec["item_code"]
		if frappe.db.exists("Item", item_code):
			result["skipped"].append(item_code)
			continue

		save_point = f"clickzen_item_{index}"
		frappe.db.savepoint(save_point)
		try:
			doc = frappe.get_doc(_build_item(spec))
			doc.insert()
			if doc.name != item_code:
				frappe.throw(
					f"Item was created as {doc.name}; expected {item_code}"
				)
		except Exception as exc:
			frappe.db.rollback(save_point=save_point)
			result["failed"].append({"item_code": item_code, "error": str(exc)})
		else:
			frappe.db.release_savepoint(save_point)
			result["created"].append(item_code)

	if commit:
		frappe.db.commit()

	return result


def validate_clickzen_items():
	"""Validate the expected ClickZen item master records."""
	results = []
	for spec in ITEMS:
		item_code = spec["item_code"]
		if not frappe.db.exists("Item", item_code):
			results.append({"item_code": item_code, "valid": False, "reason": "Missing"})
			continue

		doc = frappe.get_doc("Item", item_code)
		expected_series = spec.get("serial_no_series") or None
		checks = {
			"item_code_matches": doc.item_code == item_code,
			"item_name_matches": doc.item_name == spec["item_name"],
			"item_group_matches": doc.item_group == spec["item_group"],
			"stock_uom_nos": doc.stock_uom == STOCK_UOM,
			"maintain_stock": bool(doc.is_stock_item),
			"sales_item_matches": bool(doc.is_sales_item) == spec["is_sales_item"],
			"purchase_item_matches": bool(doc.is_purchase_item)
			== spec["is_purchase_item"],
			"serial_no_matches": bool(doc.has_serial_no) == spec["has_serial_no"],
			"batch_no_disabled": not bool(doc.has_batch_no),
			"serial_no_series_matches": (doc.serial_no_series or None) == expected_series,
		}
		results.append(
			{
				"item_code": item_code,
				"item_name": doc.item_name,
				"item_group": doc.item_group,
				"stock_uom": doc.stock_uom,
				"is_stock_item": bool(doc.is_stock_item),
				"is_sales_item": bool(doc.is_sales_item),
				"is_purchase_item": bool(doc.is_purchase_item),
				"has_serial_no": bool(doc.has_serial_no),
				"has_batch_no": bool(doc.has_batch_no),
				"serial_no_series": doc.serial_no_series,
				"checks": checks,
				"valid": all(checks.values()),
			}
		)

	failed = [result for result in results if not result["valid"]]
	existing_count = sum(1 for spec in ITEMS if frappe.db.exists("Item", spec["item_code"]))

	return {
		"expected_count": len(ITEMS),
		"existing_count": existing_count,
		"all_valid": not failed,
		"failed_count": len(failed),
		"failed": failed,
		"item_naming_by": frappe.db.get_default("item_naming_by"),
		"results": results,
	}


def _build_item(spec):
	return {
		"doctype": "Item",
		"item_code": spec["item_code"],
		"item_name": spec["item_name"],
		"item_group": spec["item_group"],
		"stock_uom": STOCK_UOM,
		"is_stock_item": 1,
		"is_sales_item": int(spec["is_sales_item"]),
		"is_purchase_item": int(spec["is_purchase_item"]),
		"has_serial_no": int(spec["has_serial_no"]),
		"has_batch_no": 0,
		"serial_no_series": spec.get("serial_no_series"),
	}


def _validate_prerequisites():
	if not frappe.db.exists("UOM", STOCK_UOM):
		frappe.throw(f"UOM {STOCK_UOM} does not exist")

	if not frappe.db.get_value("UOM", STOCK_UOM, "enabled"):
		frappe.throw(f"UOM {STOCK_UOM} is not enabled")

	for item_group in {spec["item_group"] for spec in ITEMS}:
		if not frappe.db.exists("Item Group", item_group):
			frappe.throw(f"Item Group {item_group} does not exist")


def _ensure_serial_and_batch_enabled(result):
	if not any(spec["has_serial_no"] for spec in ITEMS):
		return

	if frappe.db.get_single_value(
		"Stock Settings", "enable_serial_and_batch_no_for_item"
	):
		return

	settings = frappe.get_doc("Stock Settings")
	settings.enable_serial_and_batch_no_for_item = 1
	settings.save()
	result["settings_changed"].append(
		"Stock Settings.enable_serial_and_batch_no_for_item"
	)
