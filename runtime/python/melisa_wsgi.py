"""Local production WSGI entry point; preserve Frappe's public file middleware."""
import os
import frappe.app

frappe.app._site = 'melissa-sqlite.localhost'
frappe.app._sites_path = os.path.join(os.getcwd(), 'sites')
# Frappe resolves assets/assets.json relative to the sites working directory.
# A warm Redis cache previously masked this requirement after bench serve.
os.chdir(frappe.app._sites_path)
_application = frappe.app.application_with_statics()


def application(environ, start_response):
    def respond(status, headers, exc_info=None):
        if environ.get('PATH_INFO', '').startswith('/assets/') and not status.startswith(('2', '3')):
            headers = [(key, value) for key, value in headers if key.lower() not in ('cache-control', 'expires')]
            headers.append(('Cache-Control', 'no-store'))
        return start_response(status, headers, exc_info)
    return _application(environ, respond)
