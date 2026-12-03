import frappe
from frappe.utils import getdate

def get_active_wht_rule(transaction_type, supplier_type=None, posting_date=None):
    posting_date = getdate(posting_date) if posting_date else getdate()
    rules = frappe.get_all(
        "Nigeria WHT Rule",
        filters={"enabled": 1, "transaction_type": transaction_type},
        fields=["name", "rate", "effective_from", "effective_to", "supplier_type"],
    )
    for rule in rules:
        if supplier_type and rule.supplier_type not in (None, "", supplier_type):
            continue
        start = getdate(rule.effective_from) if rule.effective_from else None
        end = getdate(rule.effective_to) if rule.effective_to else None
        if (not start or start <= posting_date) and (not end or posting_date <= end):
            return rule
    return None
