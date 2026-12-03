import frappe
from frappe.utils import now_datetime

def submit_invoice(invoice_name):
    doc = frappe.get_doc("Sales Invoice", invoice_name)
    settings = frappe.get_single("NRS Integration Settings")
    if not settings.enabled or doc.company != settings.company:
        return
    existing = frappe.db.get_value(
        "NRS E-Invoice Log",
        {"erpnext_invoice": invoice_name, "transaction_type": "Invoice"},
        ["name", "status"],
        as_dict=True,
    )
    if existing and existing.status in ("Submitted", "Validated", "Rejected", "Unknown Outcome", "Needs Configuration"):
        return
    if existing and existing.status == "Queued":
        log = frappe.get_doc("NRS E-Invoice Log", existing.name)
    else:
        log = frappe.get_doc({
        "doctype": "NRS E-Invoice Log",
        "erpnext_invoice": invoice_name,
        "company": doc.company,
        "transaction_type": "Invoice",
        "status": "Queued",
        })
        log.insert(ignore_permissions=True)
    frappe.db.commit()
    try:
        from nigeria_compliance.nrs_integration.service import submit_to_nrs
        result = submit_to_nrs(doc, settings)
        log.reload()
        log.status = result.get("status", "Submitted")
        log.irn = result.get("irn")
        log.response_payload = frappe.as_json(result.get("response", {}))
        log.qr_data = result.get("qr_data")
        log.digital_signature = result.get("digital_signature")
        log.nrs_reference = result.get("reference")
        log.submitted_on = now_datetime()
        log.save(ignore_permissions=True)
        _sync_invoice_fields(doc.name, log)
    except Exception as exc:
        log.reload()
        log.status = "Needs Configuration" if "not configured" in str(exc).lower() else "Failed"
        log.error_message = str(exc)
        log.save(ignore_permissions=True)
        frappe.log_error(frappe.get_traceback(), "Nigeria NRS submission failed")

def _sync_invoice_fields(invoice_name, log):
    meta = frappe.get_meta("Sales Invoice")
    mapping = {
        "custom_nrs_status": log.status,
        "custom_nrs_irn": log.irn,
        "custom_nrs_qr_data": log.qr_data,
        "custom_nrs_reference": log.nrs_reference,
    }
    updates = {k: v for k, v in mapping.items() if meta.has_field(k)}
    if updates:
        frappe.db.set_value("Sales Invoice", invoice_name, updates, update_modified=False)

def process_pending_submissions():
    if not frappe.db.exists("DocType", "NRS Integration Settings"):
        return
    settings = frappe.get_single("NRS Integration Settings")
    if not settings.enabled:
        return
    names = frappe.get_all(
        "NRS E-Invoice Log",
        filters={"status": "Queued", "transaction_type": "Invoice"},
        pluck="erpnext_invoice",
        limit=50,
    )
    for name in names:
        if name:
            submit_invoice(name)
