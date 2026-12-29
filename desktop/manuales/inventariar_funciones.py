"""Read installed app definitions without opening or modifying business documents.

Run inside the existing Desktop dev container through stdin. Only app source files
are read. No settings, credentials, user records or business data are exported.
"""
import csv
import json
import os
from pathlib import Path

bench = Path('/workspace/development/frappe-bench')
apps = ['frappe', 'erpnext', 'hrms']
result = {'method': 'read_only_app_definitions', 'apps': apps, 'doctypes': [], 'reports': [], 'workspaces': [], 'pages': []}
translations = {}
for app in apps:
    base = bench / 'apps' / app / app
    translated = base / 'translations' / 'es.csv'
    if translated.exists():
        with translated.open(encoding='utf-8-sig', newline='') as stream:
            for row in csv.reader(stream):
                if len(row) >= 2:
                    translations[row[0]] = row[1]
    for path in sorted(base.rglob('*.json')):
        if not any(part in path.parts for part in ('doctype', 'report', 'workspace', 'page')):
            continue
        try:
            obj = json.loads(path.read_text(encoding='utf-8'))
        except (ValueError, OSError):
            continue
        if not isinstance(obj, dict):
            continue
        kind = obj.get('doctype')
        name = obj.get('name')
        if not name:
            continue
        source = str(path.relative_to(bench / 'apps'))
        if kind == 'DocType':
            entry = {key: obj.get(key) for key in ('name', 'module', 'istable', 'issingle', 'is_submittable', 'is_virtual', 'is_tree', 'allow_import', 'read_only', 'editable_grid')}
            entry.update(app=app, source=source)
            entry['fields'] = [{k: f.get(k) for k in ('fieldname', 'label', 'fieldtype', 'options', 'reqd', 'read_only', 'hidden')} for f in obj.get('fields', []) if f.get('fieldtype') not in ('Password', 'HTML', 'Button', 'Section Break', 'Column Break', 'Tab Break', 'Fold', 'Heading', 'Image')]
            entry['actions'] = [a.get('action') for a in obj.get('actions', []) if a.get('action')]
            entry['permissions'] = [{k: p.get(k) for k in ('role', 'read', 'write', 'create', 'submit', 'cancel', 'delete', 'report', 'import', 'export')} for p in obj.get('permissions', [])]
            result['doctypes'].append(entry)
        elif kind == 'Report':
            result['reports'].append({**{k: obj.get(k) for k in ('name', 'module', 'ref_doctype', 'report_type', 'disabled')}, 'app': app, 'source': source})
        elif kind == 'Workspace':
            result['workspaces'].append({**{k: obj.get(k) for k in ('name', 'label', 'module', 'public', 'is_hidden')}, 'app': app, 'source': source, 'links': [{k: v.get(k) for k in ('label', 'link_type', 'link_to')} for v in obj.get('links', [])], 'shortcuts': [{k: v.get(k) for k in ('label', 'type', 'link_to')} for v in obj.get('shortcuts', [])]})
        elif kind == 'Page':
            result['pages'].append({**{k: obj.get(k) for k in ('name', 'title', 'module', 'standard', 'system_page')}, 'app': app, 'source': source})

for category in ('doctypes', 'reports', 'workspaces', 'pages'):
    for item in result[category]:
        item['label_es'] = translations.get(item.get('title') or item.get('label') or item['name'], item['name'])
        for field in item.get('fields', []):
            field['label_es'] = translations.get(field.get('label'), field.get('label'))
import frappe
os.chdir(bench)
frappe.init(site='melissa-sqlite.localhost', sites_path=str(bench / 'sites'))
frappe.connect()
try:
    result['installed_apps'] = frappe.get_installed_apps()
    for category, table in [('doctypes', 'DocType'), ('reports', 'Report'), ('workspaces', 'Workspace'), ('pages', 'Page')]:
        registered = {row[0] for row in frappe.db.sql(f'SELECT name FROM `tab{table}`')}
        for item in result[category]:
            item['registered'] = item['name'] in registered
        result.setdefault('registry_counts', {})[category] = len(registered)
        result.setdefault('unmatched_registry_names', {})[category] = sorted(registered - {d['name'] for d in result[category]})
finally:
    frappe.db.rollback()
    frappe.destroy()
result['counts'] = {key: len(result[key]) for key in ('doctypes', 'reports', 'workspaces', 'pages')}
result['counts']['main_doctypes'] = sum(not d.get('istable') for d in result['doctypes'])
result['counts']['child_doctypes'] = sum(bool(d.get('istable')) for d in result['doctypes'])
print(json.dumps(result, ensure_ascii=True, separators=(',', ':')))
