import frappe
from frappe.model.document import Document

class NRSIntegrationSettings(Document):
    def validate(self):
        if self.enabled and not self.company:
            frappe.throw("Company is required when NRS integration is enabled.")
        if self.enabled and not self.taxpayer_id:
            frappe.throw("Company Tax ID is required when NRS integration is enabled.")
