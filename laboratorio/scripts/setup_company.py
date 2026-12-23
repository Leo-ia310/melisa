"""Run the original setup wizard for the development company authorized by the user."""
import os
from datetime import date
from pathlib import Path

import frappe
from frappe.desk.page.setup_wizard.setup_wizard import setup_complete

bench = Path('/workspace/development/frappe-bench')
os.chdir(bench)
frappe.init(site='melissa-sqlite.localhost', sites_path=str(bench / 'sites'))
frappe.connect()
frappe.set_user('Administrator')
try:
    if not frappe.is_setup_complete():
        year = date.today().year
        result = setup_complete({
            'language': 'Spanish', 'country': 'Nicaragua', 'currency': 'NIO',
            'timezone': 'America/Managua', 'company_name': 'MELISA Desarrollo',
            'company_abbr': 'MLD', 'chart_of_accounts': 'Standard',
            'fy_start_date': f'{year}-01-01', 'fy_end_date': f'{year}-12-31',
            'enable_telemetry': 0,
        })
        assert result.get('status') == 'ok', result
    user = frappe.get_doc('User', 'Administrator')
    user.language = 'es'
    user.time_zone = 'America/Managua'
    user.save()
    settings = frappe.get_single('System Settings')
    settings.language = 'es'
    settings.save()
    print_settings = frappe.get_single('Print Settings')
    print_settings.pdf_generator = 'wkhtmltopdf'
    print_settings.save()
    assert frappe.db.exists('Company', 'MELISA Desarrollo')
    frappe.db.commit()
    print('Asistente oficial completado: MELISA Desarrollo / Nicaragua / NIO / America/Managua.')
except Exception:
    frappe.db.rollback()
    raise
finally:
    frappe.destroy()
