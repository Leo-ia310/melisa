"""Configure local branding and compile Spanish vocabulary using official Babel."""
import json
import re
from pathlib import Path
from babel.messages.pofile import read_po
from babel.messages.mofile import write_mo
import frappe

frappe.init(site='melissa-sqlite.localhost', sites_path='sites')
frappe.connect()
frappe.set_user('Administrator')
assert frappe.conf.db_type == 'sqlite'
frappe.db.commit()
frappe.db._conn.commit()
frappe.db.sql('BEGIN IMMEDIATE')
source = Path(frappe.get_app_path('erpnext'))
js = (source/'public/js/melisa/escritorio.js').read_text()
raw = re.search(r'const traducciones = (\{.*?\});', js, re.S).group(1)
overrides = json.loads(re.sub(r',\s*}', '}', raw))
with (source/'locale/es.po').open('rb') as stream:
    catalog = read_po(stream)
for key, value in overrides.items():
    catalog.add(key, value)
    catalog[key].string = value
    catalog[key].flags.discard('fuzzy')
destination = Path('sites/assets/locale/es/LC_MESSAGES/erpnext.mo')
destination.parent.mkdir(parents=True, exist_ok=True)
with destination.open('wb') as stream:
    write_mo(stream, catalog)
logo = '/assets/erpnext/images/melisa-logo-temporal.jpeg'
for doctype in ('Navbar Settings', 'Website Settings'):
    doc = frappe.get_single(doctype)
    if doc.meta.has_field('app_logo'):
        doc.app_logo = logo
    if doc.meta.has_field('app_name'):
        doc.app_name = 'MELISA'
    doc.save()
frappe.db.commit()
frappe.clear_cache()
frappe.translate.clear_cache()
Path('sites/assets/assets.json').touch()
print(json.dumps({'branding': 'MELISA', 'language': 'es', 'spanish_overrides': len(overrides), 'compiled_spanish_messages': len(catalog)}, ensure_ascii=False))
frappe.destroy()
