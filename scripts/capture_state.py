import importlib
import json
import os
import platform
import stat
import subprocess
from datetime import datetime
from pathlib import Path

import frappe

bench = Path('/workspace/development/frappe-bench')
os.chdir(bench)


def command(args, cwd=None):
    return subprocess.check_output(args, cwd=cwd, text=True).strip()


state = {
    'captured_at': datetime.now().astimezone().isoformat(),
    'site': 'melisa.localhost',
    'python': platform.python_version(),
    'node': command(['node', '--version']),
    'yarn': command(['yarn', '--version']),
    'bench': command(['bench', '--version']),
    'wkhtmltopdf': command(['wkhtmltopdf', '--version']),
    'apps': {},
}
for app in ('frappe', 'erpnext', 'hrms'):
    path = bench / 'apps' / app
    state['apps'][app] = {
        'version': importlib.import_module(app).__version__,
        'commit': command(['git', 'rev-parse', 'HEAD'], path),
        'upstream': command(['git', 'remote', 'get-url', 'upstream'], path),
        'shallow': command(['git', 'rev-parse', '--is-shallow-repository'], path) == 'true',
        'commits_in_release_history': int(command(['git', 'rev-list', '--count', 'HEAD'], path)),
        'tracked_changes': command(['git', 'status', '--porcelain', '--untracked-files=no'], path),
    }

frappe.init(site='melisa.localhost', sites_path=str(bench / 'sites'))
frappe.connect()
frappe.set_user('Administrator')
try:
    settings = frappe.get_single('System Settings')
    defaults = frappe.get_single('Global Defaults')
    state['installed_apps'] = frappe.get_installed_apps()
    state['regional_settings'] = {
        'language': settings.language, 'country': settings.country,
        'time_zone': settings.time_zone, 'currency': defaults.default_currency,
        'default_company': defaults.default_company,
    }
    state['mariadb'] = frappe.db.sql('select version()')[0][0]
    state['scheduler_enabled'] = bool(settings.enable_scheduler and not frappe.conf.scheduler_disabled)
    state['site_config_permissions'] = oct(stat.S_IMODE((bench / 'sites/melisa.localhost/site_config.json').stat().st_mode))
    state['sample_invoices'] = {}
    for doctype in ('Sales Invoice', 'Purchase Invoice'):
        state['sample_invoices'][doctype] = frappe.get_all(
            doctype, filters={'company': 'MELISA Desarrollo', 'docstatus': 1},
            fields=['name', 'grand_total', 'outstanding_amount'], order_by='name')
    state['sample_stock'] = frappe.get_all('Bin', filters={'item_code': 'PRUEBA-MELISA-001'},
                                         fields=['warehouse', 'actual_qty'], order_by='warehouse')
finally:
    frappe.db.rollback()
    frappe.destroy()

output = json.dumps(state, indent=2, ensure_ascii=False, default=str)
(bench.parent / 'state.json').write_text(output, encoding='utf-8')
print(output)
