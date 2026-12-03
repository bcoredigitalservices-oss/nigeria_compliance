"""
Implement this adapter only from the current NRS-issued API specification.

Expected contract:
- authenticate(settings) -> access token / session
- build_invoice_payload(invoice, settings) -> dict
- submit_invoice(payload, settings) -> dict
- get_invoice_status(reference, settings) -> dict
- cancel_invoice(reference, reason, settings) -> dict

Do not log credentials or private signing keys. Use frappe.conf / Password fields
for secrets, HTTPS, timeouts, idempotency keys and response verification.
"""
