"""Read only: required fields and existing fictional-site setup, no secrets."""
import json
import frappe
frappe.init(site='melissa-sqlite.localhost',sites_path='sites')
frappe.connect()
result = {}
for dt in ['Employee','Department','Designation','Branch','Salary Structure','Salary Structure Assignment','Attendance','Leave Type','Leave Allocation','Leave Application','Expense Claim','Expense Claim Type','Payroll Entry','Bank','Bank Account','Asset','Asset Category','Purchase Receipt','Delivery Note']:
    meta=frappe.get_meta(dt)
    result[dt]={'required':[{k:getattr(f,k,None) for k in ('fieldname','fieldtype','options','default')} for f in meta.fields if f.reqd]}
for dt in ['Employee','Department','Designation','Branch','Salary Component','Salary Structure','Holiday List','Warehouse']:
    result.setdefault(dt,{})['existing'] = frappe.get_all(dt,pluck='name',limit_page_length=8)
result['HR Settings']={f:frappe.db.get_single_value('HR Settings',f) for f in ['emp_created_by','standard_working_hours'] if frappe.get_meta('HR Settings').has_field(f)}
print(json.dumps(result,ensure_ascii=False,indent=2,default=str))
frappe.destroy()
