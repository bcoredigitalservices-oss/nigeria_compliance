frappe.query_reports["NRS Invoice Reconciliation"] = {
    filters: [
        {fieldname: "company", label: __("Company"), fieldtype: "Link", options: "Company"},
        {fieldname: "status", label: __("Status"), fieldtype: "Select",
         options: "\nQueued\nSubmitted\nValidated\nRejected\nFailed\nUnknown Outcome\nNeeds Configuration\nNeeds Review\nCancelled"}
    ]
};
