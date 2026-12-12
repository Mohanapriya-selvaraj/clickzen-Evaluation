// Copyright (c) 2026, ClickZen and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Rental Booking", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on("Rental Booking", {
    setup(frm) {
        frm.set_query("item", "rental_items", function() {
            return {
                filters: {
                    custom_allow_rental: 1
                }
            };
        });
        frm.set_query("serial_no", "rental_items", function(doc, cdt, cdn) {

            return {
                filters: {
                    item_code: locals[cdt][cdn].item,
                    
                    custom_rental_status: "Available"
                }
            };
        });
    },
    refresh(frm) {
        if (frm.doc.docstatus != 1) {
            return;
        }
        let rows = frm.doc.rental_items;
          let checkout= false;
         let checkin = false;
        for (let row of rows) {
            if (!row.checked_out_on) {
                checkout= true;
            }
             if (!row.checked_in_on) {
                checkin= true;
            }
        }
        if (checkout) {
            frm.add_custom_button("Check Out", function() {
                ask(frm, true);
            });
        } 
        else if (checkin) {
            frm.add_custom_button("Check In", function() {
                ask(frm, false);
            });
        } else if (!frm.doc.payment_entry) {
            frm.add_custom_button("Make Payment", function() {
                frm.call({
                    method: "make_payment",
                    doc: frm.doc
                }).then(function(r) {
                    if (r.message) {
                        frappe.set_route("Form", "Payment Entry", r.message);
                    }
                });
            });
        } else {
            frm.add_custom_button("Open Payment Entry", function() {
                frappe.set_route("Form","Payment Entry",frm.doc.payment_entry);
            });
        }
    }
});
function ask(frm, is_out) {

    let rows = frm.doc.rental_items;
    let pending = rows;

    let fields = [
        {
            fieldname: "when",
            fieldtype: "Datetime",
            label: is_out ? "Check Out Date/Time" : "Return Date/Time",
            default: frappe.datetime.now_datetime(),
            reqd: 1
        }
    ];

    for (let i = 0; i < pending.length; i++) {

        fields.push({
            fieldtype: "Section Break",
            label: pending[i].item + " - " + pending[i].serial_no
        });

        fields.push({
            fieldname: "condition_" + i,
            fieldtype: "Select",
            label: "Condition",
            options: "\nExcellent\nGood\nAverage\nPoor\nDamaged",
            reqd: 1
        });

        if (!is_out) {
            fields.push({
                fieldname: "reason_" + i,
                fieldtype: "Small Text",
                label: "Condition Change Reason"
            });
            fields.push({
                fieldname: "damage_" + i,
                fieldtype: "Currency",
                label: "Damage Charge"
            });
        }
    }
    let dialog = new frappe.ui.Dialog({
        title: is_out ? "Check Out Items" : "Check In Items",
        fields: fields,
        primary_action_label: "Confirm",
        primary_action(values) {
            let conditions = [];
            for (let i = 0; i < pending.length; i++) {

                conditions.push(   {
                 name: pending[i].name,
                    condition: values["condition_" + i],
                reason: values["reason_" + i],
                 damage: values["damage_" + i] || 0
                });
            }
            dialog.get_primary_btn().prop("disabled", true);

            frm.call({
                method: is_out ? "check_out" : "check_in",
                doc: frm.doc,
                args: {
                    when: values.when,
                    conditions: JSON.stringify(conditions)
                }
            }).then(function() {
                dialog.hide();
                frm.reload_doc();
            });
        }
    });
    dialog.show();
}
