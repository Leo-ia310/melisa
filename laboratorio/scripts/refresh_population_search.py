"""Rebuild search with the supported API after the exclusive naming batch."""
from population_common import *
from frappe.utils.global_search import rebuild_for_doctype
try:
    for dt in ['Customer','Supplier','Item','Contact','Employee','Sales Invoice','Purchase Invoice','Sales Order','Purchase Order','Quotation','Salary Slip']:
        rebuild_for_doctype(dt)
        frappe.db.commit()
        print('Búsqueda actualizada: '+dt,flush=True)
    frappe.clear_cache()
    finish('search')
except Exception:
    fail('search')
    raise
