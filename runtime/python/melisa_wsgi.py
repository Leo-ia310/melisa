"""Local production WSGI entry point; preserve Frappe's public file middleware."""
import os
import frappe.app

frappe.app._site = 'melissa-sqlite.localhost'
frappe.app._sites_path = os.path.join(os.getcwd(), 'sites')
application = frappe.app.application_with_statics()
