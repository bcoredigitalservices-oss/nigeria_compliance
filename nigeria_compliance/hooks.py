app_name = "nigeria_compliance"
app_title = "Nigeria Compliance"
app_publisher = "Custom"
app_description = "Nigeria VAT, WHT and NRS e-invoicing integration framework for ERPNext"
app_email = "admin@example.com"
app_license = "MIT"

required_apps = ["frappe", "erpnext"]

doctype_js = {
    "Sales Invoice": "public/js/sales_invoice.js",
}

doc_events = {
    "Sales Invoice": {
        "on_submit": "nigeria_compliance.nrs_integration.events.queue_sales_invoice",
        "on_cancel": "nigeria_compliance.nrs_integration.events.queue_sales_invoice_cancellation",
    }
}

scheduler_events = {
    "cron": {
        "*/10 * * * *": [
            "nigeria_compliance.nrs_integration.queue.process_pending_submissions"
        ]
    }
}

after_install = "nigeria_compliance.install.after_install"
