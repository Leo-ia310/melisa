"""Read-only inspection; deliberately excludes site configuration and credentials."""
import json
from pathlib import Path
import frappe

frappe.init(site='melissa-sqlite.localhost', sites_path='sites')
frappe.connect()
result = {'charts': [], 'number_cards': [], 'language': frappe.db.get_single_value('System Settings', 'language'),
          'user_language': frappe.db.get_value('User', 'Administrator', 'language')}
for doctype, key in [('Dashboard Chart', 'charts'), ('Number Card', 'number_cards')]:
    for row in frappe.get_all(doctype, fields=['name', 'filters_json', 'dynamic_filters_json'], limit_page_length=0):
        if 'fiscal_year' in ((row.filters_json or '') + (row.dynamic_filters_json or '')):
            result[key].append(dict(row))
assets = json.loads(Path('sites/assets/assets.json').read_text())
result['assets'] = {k: {'url': v, 'exists': Path('sites' + v).exists()} for k,v in assets.items() if k in ('point-of-sale.bundle.js','erpnext.bundle.js','erpnext.bundle.css')}
print(json.dumps(result, default=str, ensure_ascii=False, indent=2))
frappe.destroy()
