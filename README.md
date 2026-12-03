# Nigeria Compliance for ERPNext 16

Installable Frappe app scaffold for Nigeria tax administration and NRS Merchant-Buyer Solution integration.

## Included
- NRS Integration Settings (single DocType)
- Nigeria WHT Rule
- Nigeria Tax Category
- NRS E-Invoice Log
- NRS Invoice Reconciliation report
- Sales Invoice custom fields created on install
- Queue hook on submitted Sales Invoices (disabled until settings enabled)
- Scheduler and adapter boundary

## Compatibility
Designed for Frappe/ERPNext v16. Test first on a staging site matching your production build.

## Install
From your bench directory:

```bash
bench get-app /path/to/nigeria_compliance
bench --site your-site install-app nigeria_compliance
bench --site your-site migrate
bench restart
```

If distributing as a git repository, push this folder to a private Git repository and use:
```bash
bench get-app https://your-git-host/your-org/nigeria_compliance.git
bench --site your-site install-app nigeria_compliance
```

## Configure
1. Open the **NRS Integration Settings** single DocType.
2. Select your Nigerian company, set Environment to Sandbox, enter the current NRS-issued base URL and exact endpoint paths, Tax ID and credentials.
3. Keep **Enable NRS Integration** unchecked until the API adapter has been implemented and sandbox-tested.
4. Create Nigeria Tax Category records for Standard Rated, Zero Rated, Exempt, Outside Scope and Suspended.
5. Create Nigeria WHT Rule records with rates and effective dates verified by your Nigerian tax adviser / current regulations.
6. Run the NRS Invoice Reconciliation report.

## NRS adapter is intentionally not activated
The NRS API contract can change and this package does not guess endpoint paths, payload schema, token flow, signing algorithm, QR format or callback authentication. The `nrs_integration/adapter.py` file documents the adapter contract. `service.py` safely blocks submission until the current NRS sandbox specification is implemented and tested. This prevents accidental malformed submissions or false claims of fiscalization.

## Tax note
The app provides configuration masters and an integration framework. It does not automatically calculate statutory VAT/WHT on invoices or file tax returns. Use ERPNext Sales/Purchase Taxes and Charges Templates and verified WHT rules. Tax law eligibility, thresholds, rates and effective dates must be confirmed before production use.

## Security
- Do not commit credentials.
- Keep secrets in Password fields and restrict System Manager access.
- Use HTTPS.
- Do not store private keys in source code.
- Restrict log access because payloads may contain taxpayer and customer data.
