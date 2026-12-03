frappe.ui.form.on("Sales Invoice", {
    refresh(frm) {
        if (frm.doc.docstatus === 1 && frm.doc.custom_nrs_status) {
            frm.add_custom_button(__("View NRS Logs"), () => {
                frappe.set_route("List", "NRS E-Invoice Log", {
                    erpnext_invoice: frm.doc.name
                });
            }, __("Nigeria Compliance"));
        }
    }
});
