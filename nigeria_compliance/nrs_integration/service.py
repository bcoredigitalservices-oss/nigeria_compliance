"""
NRS adapter boundary.

This module intentionally does not invent NRS URLs, payload schemas, authentication
or cryptographic signing. Populate the endpoints and mapping using the current
NRS sandbox OpenAPI/developer specification supplied to the taxpayer.
"""
import frappe

def submit_to_nrs(invoice, settings):
    required = [
        settings.base_url,
        settings.authentication_endpoint,
        settings.invoice_submission_endpoint,
        settings.client_id,
        settings.client_secret,
    ]
    if not all(required):
        frappe.throw("NRS sandbox is not fully configured. Set base URL, authentication endpoint, submission endpoint, client ID and client secret.")
    frappe.throw(
        "NRS adapter is not activated: implement/verify the current NRS authentication, "
        "invoice payload and signature contract in nigeria_compliance.nrs_integration.adapter "
        "before submitting live requests."
    )
