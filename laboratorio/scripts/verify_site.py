"""Check modules, login, locale and an original invoice PDF without creating business documents."""
import json
import os
import sys
from pathlib import Path

import frappe
import requests

SITE = sys.argv[1] if len(sys.argv) > 1 else "melissa-sqlite.localhost"
BENCH = Path("/workspace/development/frappe-bench")
os.chdir(BENCH)
results = []


def check(name, callback):
    try:
        details = callback()
        results.append({"test": name, "passed": True, "details": details})
    except Exception as exc:
        results.append({"test": name, "passed": False, "error": f"{type(exc).__name__}: {exc}"})


frappe.init(site=SITE, sites_path=str(BENCH / "sites"))
frappe.connect()
frappe.set_user("Administrator")
try:
    def installed_apps():
        apps = frappe.get_installed_apps()
        assert {'frappe', 'erpnext', 'hrms'}.issubset(set(apps)), apps
        return apps
    check("installed_apps", installed_apps)
    for label, doctypes in {
        "Contabilidad": ["Account", "Journal Entry", "GL Entry"],
        "Inventario": ["Item", "Warehouse", "Stock Entry", "Stock Ledger Entry"],
        "Ventas y facturacion": ["Sales Order", "Sales Invoice"],
        "Compras": ["Purchase Order", "Purchase Invoice"],
        "Clientes y proveedores": ["Customer", "Supplier"],
        "Cobros y pagos": ["Payment Entry", "Payment Ledger Entry"],
        "Recursos humanos": ["Employee", "Leave Application"],
        "Nomina": ["Salary Structure", "Salary Slip", "Payroll Entry"],
        "Reportes": ["Report"],
    }.items():
        def inspect(doctypes=doctypes):
            counts = {}
            for doctype in doctypes:
                meta = frappe.get_meta(doctype)
                assert meta.fields, f"No metadata: {doctype}"
                assert frappe.has_permission(doctype, "read"), f"No permission: {doctype}"
                counts[doctype] = frappe.db.count(doctype)
            return {"metadata_permissions_queries": counts, "transactional_test": False}
        check(label, inspect)

    def locale():
        settings = frappe.get_single("System Settings")
        defaults = frappe.get_single("Global Defaults")
        assert settings.language == "es"
        assert settings.country == "Nicaragua"
        assert settings.time_zone == "America/Managua"
        assert defaults.default_currency == "NIO"
        return {"language": settings.language, "country": settings.country,
                "timezone": settings.time_zone, "currency": defaults.default_currency}
    check("Configuracion regional", locale)

    def login():
        password = Path("/run/lab-secrets/admin-password.txt").read_text().strip()
        with requests.Session() as session:
            session.headers["Host"] = SITE
            response = session.post("http://web:8001/api/method/login",
                                    data={"usr": "Administrator", "pwd": password}, timeout=45)
            response.raise_for_status()
            response = session.get("http://web:8001/api/method/frappe.auth.get_logged_user", timeout=45)
            response.raise_for_status()
            assert response.json()["message"] == "Administrator"
        return "Sesion autenticada Administrator correcta"
    check("Inicio de sesion HTTP", login)


    def invoice_pdf():
        name = frappe.db.get_value('Sales Invoice', {'company': 'MELISA Desarrollo', 'docstatus': 1}, 'name')
        assert name, 'Primero ejecutar la prueba transaccional de facturacion'
        password = Path('/run/lab-secrets/admin-password.txt').read_text().strip()
        with requests.Session() as session:
            session.headers['Host'] = SITE
            session.post('http://web:8001/api/method/login',
                         data={'usr': 'Administrator', 'pwd': password}, timeout=45).raise_for_status()
            response = session.get('http://web:8001/api/method/frappe.utils.print_format.download_pdf',
                                   params={'doctype': 'Sales Invoice', 'name': name, 'no_letterhead': 1}, timeout=120)
            response.raise_for_status()
            assert response.content.startswith(b'%PDF') and len(response.content) > 500
            (BENCH.parent / 'invoice-smoke.pdf').write_bytes(response.content)
        return {'invoice': name, 'bytes': len(response.content), 'source': 'Formato original ERPNext por HTTP'}
    check('PDF de factura original', invoice_pdf)
finally:
    frappe.db.rollback()
    frappe.destroy()

output = BENCH.parent / "verification.json"
output.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(results, ensure_ascii=False, indent=2))
sys.exit(0 if all(result["passed"] for result in results) else 1)
