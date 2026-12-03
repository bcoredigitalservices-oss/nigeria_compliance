import frappe

def execute(filters=None):
    columns = [
        {"label":"Invoice","fieldname":"erpnext_invoice","fieldtype":"Link","options":"Sales Invoice","width":160},
        {"label":"Company","fieldname":"company","fieldtype":"Link","options":"Company","width":140},
        {"label":"Type","fieldname":"transaction_type","fieldtype":"Data","width":110},
        {"label":"Status","fieldname":"status","fieldtype":"Data","width":130},
        {"label":"IRN","fieldname":"irn","fieldtype":"Data","width":190},
        {"label":"NRS Reference","fieldname":"nrs_reference","fieldtype":"Data","width":180},
        {"label":"Submitted On","fieldname":"submitted_on","fieldtype":"Datetime","width":160},
        {"label":"Error","fieldname":"error_message","fieldtype":"Data","width":240},
    ]
    conditions = ""
    values = {}
    if filters and filters.get("company"):
        conditions += " and company=%(company)s"
        values["company"] = filters["company"]
    if filters and filters.get("status"):
        conditions += " and status=%(status)s"
        values["status"] = filters["status"]
    data = frappe.db.sql(
        """select erpnext_invoice, company, transaction_type, status, irn,
                  nrs_reference, submitted_on, error_message
           from `tabNRS E-Invoice Log` where 1=1 """ + conditions +
        " order by creation desc", values, as_dict=True
    )
    return columns, data
