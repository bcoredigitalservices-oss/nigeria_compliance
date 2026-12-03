import frappe

def after_install():
    create_sales_invoice_custom_fields()

def create_sales_invoice_custom_fields():
    fields = [
        {"fieldname":"custom_nrs_status","label":"NRS Status","fieldtype":"Data","read_only":1,"insert_after":"status"},
        {"fieldname":"custom_nrs_irn","label":"NRS IRN","fieldtype":"Data","read_only":1,"insert_after":"custom_nrs_status"},
        {"fieldname":"custom_nrs_reference","label":"NRS Reference","fieldtype":"Data","read_only":1,"insert_after":"custom_nrs_irn"},
        {"fieldname":"custom_nrs_qr_data","label":"NRS QR Data","fieldtype":"Long Text","read_only":1,"insert_after":"custom_nrs_reference"},
    ]
    for field in fields:
        if not frappe.db.exists("Custom Field", {"dt":"Sales Invoice","fieldname":field["fieldname"]}):
            frappe.get_doc({"doctype":"Custom Field","dt":"Sales Invoice",**field}).insert(ignore_permissions=True)
    frappe.db.commit()
