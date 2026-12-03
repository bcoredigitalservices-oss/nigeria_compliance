import frappe

def queue_sales_invoice(doc, method=None):
    settings = frappe.get_single("NRS Integration Settings")
    if not settings.enabled:
        return
    if doc.company != settings.company:
        return
    if doc.doctype != "Sales Invoice":
        return
    # Queue after commit so ERPNext's invoice transaction is not blocked by NRS.
    frappe.enqueue(
        "nigeria_compliance.nrs_integration.queue.submit_invoice",
        queue="short",
        enqueue_after_commit=True,
        invoice_name=doc.name,
    )

def queue_sales_invoice_cancellation(doc, method=None):
    settings = frappe.get_single("NRS Integration Settings")
    if not settings.enabled or doc.company != settings.company:
        return
    # Cancellation is deliberately queued for manual review until the current
    # NRS cancellation specification and eligibility rules are configured.
    log = frappe.get_doc({
        "doctype": "NRS E-Invoice Log",
        "erpnext_invoice": doc.name,
        "company": doc.company,
        "transaction_type": "Cancellation",
        "status": "Needs Review",
        "request_payload": frappe.as_json({"invoice": doc.name, "action": "cancel"}),
        "error_message": "Cancellation queued for review. Configure and verify the NRS cancellation API before enabling automatic cancellation."
    })
    log.insert(ignore_permissions=True)
