# Copyright (c) 2026, ClickZen and contributors
# For license information, please see license.txt


import frappe

def execute(filters=None):
    filters = frappe._dict(filters or {})
    filters.setdefault("customer", None)
    data = frappe.db.sql("""
        select b.name as booking, b.customer, b.customer_email,
        i.item, b.end_date,datediff(curdate(), b.end_date) as days_overdue
        from`tabRental Booking` b
        join`tabRental Booking Item` i on i.parent = b.name
        where b.docstatus = 1 and b.status in ('Checked Out', 'Overdue')
        and b.end_date < curdate() and b.end_date between %(from_date)s and %(to_date)s
        and (%(customer)s is Null or b.customer = %(customer)s)
        order by b.end_date
    """, filters, as_dict=True)

    columns = [
        "Booking:Link/Rental Booking:250",
        "Customer:Link/Customer:250",
        "Customer Email:Data:250",
        "Item:Link/Item:200",
        "End Date:Date:120",
        "Days Overdue:Int:120"
    ]

    return columns, data
