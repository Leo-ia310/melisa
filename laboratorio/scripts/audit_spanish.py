"""List untranslated POS interface literals, excluding record values."""
import gettext
import json
import re
from pathlib import Path

root = Path('apps/erpnext/erpnext')
with Path('sites/assets/locale/es/LC_MESSAGES/erpnext.mo').open('rb') as stream:
    erp = gettext.GNUTranslations(stream)
with Path('sites/assets/locale/es/LC_MESSAGES/frappe.mo').open('rb') as stream:
    base = gettext.GNUTranslations(stream)
keys = set()
for file in (root/'selling/page/point_of_sale').glob('*.js'):
    keys.update(re.findall(r'__\(\s*"([^"\n]+)"', file.read_text()))
missing = sorted(k for k in keys if erp.gettext(k) == k and base.gettext(k) == k)
print(json.dumps({'pos_messages': len(keys), 'missing': missing}, ensure_ascii=False, indent=2))
