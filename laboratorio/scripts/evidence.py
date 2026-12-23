import importlib
import json
import os
import platform
import sqlite3
from datetime import datetime
from pathlib import Path

import frappe

root = Path('/workspace/development/frappe-bench')
os.chdir(root)
site = 'melissa-sqlite.localhost'
frappe.init(site=site, sites_path=str(root / 'sites'))
frappe.connect()
frappe.set_user('Administrator')
try:
    assert frappe.conf.db_type == 'sqlite', frappe.conf.db_type
    databases = frappe.db.sql('PRAGMA database_list')
    main = next(row[2] for row in databases if row[1] == 'main')
    assert str(Path(main).resolve()).startswith(str(root / 'sites' / site) + '/')
    settings = frappe.get_single('System Settings')
    defaults = frappe.get_single('Global Defaults')
    data = {
        'captured_at': datetime.now().astimezone().isoformat(),
        'site': site, 'db_type': frappe.conf.db_type,
        'sqlite_version_python': sqlite3.sqlite_version,
        'sqlite_version_connection': frappe.db.sql('select sqlite_version()')[0][0],
        'database_path': main, 'database_bytes': Path(main).stat().st_size,
        'journal_mode': frappe.db.sql('PRAGMA journal_mode')[0][0],
        'integrity_check': frappe.db.sql('PRAGMA integrity_check'),
        'python': platform.python_version(),
        'versions': {app: importlib.import_module(app).__version__ for app in ('frappe','erpnext','hrms')},
        'installed_apps': frappe.get_installed_apps(),
        'region': {'language': settings.language, 'country': settings.country,
                   'timezone': settings.time_zone, 'currency': defaults.default_currency},
        'sample': {},
    }
    for doctype in ('Sales Invoice', 'Purchase Invoice'):
        data['sample'][doctype] = frappe.get_all(doctype, filters={'company':'MELISA Desarrollo','docstatus':1},
                                                fields=['name','grand_total','outstanding_amount'], order_by='name')
    data['sample']['Bin'] = frappe.get_all('Bin', filters={'item_code':'PRUEBA-MELISA-001'},
                                          fields=['warehouse','actual_qty'], order_by='warehouse')
    data['sample']['Salary Slip'] = frappe.get_all('Salary Slip', filters={'company':'MELISA Desarrollo','docstatus':1},
                                                  fields=['employee','gross_pay','net_pay'])
    result = json.dumps(data, indent=2, ensure_ascii=False, default=str)
    (root.parent / 'sqlite-evidence.json').write_text(result, encoding='utf-8')
    print(result)
finally:
    frappe.db.rollback()
    frappe.destroy()
