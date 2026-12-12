// Copyright (c) 2026, ClickZen and contributors
// For license information, please see license.txt


frappe.query_reports["Overdue Rental Report"] = {
    filters: [
        {fieldname: "customer", label: "Customer", fieldtype: "Link", options: "Customer"},
        {fieldname: "from_date", label: "From Date", fieldtype: "Date", default: frappe.datetime.month_start(), reqd: 1},
        {fieldname: "to_date", label: "To Date", fieldtype: "Date", default: frappe.datetime.get_today(), reqd: 1}
    ],

    formatter(value, row, column, data, default_formatter) {
        value = default_formatter(value, row, column, data);

        if (column.fieldname === "days_overdue")
            value = `<span class="indicator-pill ${data.days_overdue >= 5 ? "red" : "yellow"}">${value}</span>`;

        return value;
    }
};
