import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

MODULE = "Nigeria Compliance"


def after_install():
    create_sales_invoice_custom_fields()


def create_sales_invoice_custom_fields():
    base = {"fieldtype": "Data", "read_only": 1, "module": MODULE}
    custom_fields = {
        "Sales Invoice": [
            {**base, "fieldname": "custom_nrs_status", "label": "NRS Status", "insert_after": "status"},
            {**base, "fieldname": "custom_nrs_irn", "label": "NRS IRN", "insert_after": "custom_nrs_status"},
            {**base, "fieldname": "custom_nrs_reference", "label": "NRS Reference", "insert_after": "custom_nrs_irn"},
            {**base, "fieldname": "custom_nrs_qr_data", "label": "NRS QR Data", "fieldtype": "Long Text", "insert_after": "custom_nrs_reference"},
        ]
    }
    create_custom_fields(custom_fields, update=True)
    frappe.db.commit()
