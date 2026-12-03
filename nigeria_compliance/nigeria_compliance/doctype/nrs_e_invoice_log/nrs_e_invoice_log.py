import frappe
from frappe.model.document import Document

class NRSEInvoiceLog(Document):
    def validate(self):
        if self.erpnext_invoice and self.company:
            invoice_company = frappe.db.get_value("Sales Invoice", self.erpnext_invoice, "company")
            if invoice_company and invoice_company != self.company:
                frappe.throw("Company must match the linked Sales Invoice.")
