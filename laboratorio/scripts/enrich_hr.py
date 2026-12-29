"""Fictional workforce with ordinary names; no real IDs or statutory claims."""
from datetime import timedelta
from calendar import monthrange
from population_common import *

try:
    assert state['stages'].get('names')
    company=frappe.get_doc('Company',COMPANY)
    departments=[]
    labels=['Administración','Contabilidad','Ventas','Compras','Operaciones','Bodega','Recursos humanos']
    for i,label in enumerate(labels):
        departments.append(put(f'department-{i}','Department',{'department_name':label,'company':COMPANY,'parent_department':'All Departments'},filters={'department_name':label,'company':COMPANY}))
    titles=['Asistente administrativo','Analista contable','Ejecutivo de ventas','Analista de compras','Coordinador de operaciones','Auxiliar de bodega','Especialista de personal']
    for i,title in enumerate(titles):
        put(f'designation-{i}','Designation',{'designation_name':title},filters={'name':title})
    branches=[]
    for i,label in enumerate(['Managua Central','Granada Centro','León Norte']):
        branches.append(put(f'branch-{i}','Branch',{'branch':label},filters={'name':label}))
    if frappe.db.exists('Holiday List','PRUEBA-MELISA Calendario 2026') or 'Holiday List:PRUEBA-MELISA Calendario 2026' in state['renames']:
        calendar=rename('Holiday List','PRUEBA-MELISA Calendario 2026','Calendario laboral 2026',{'holiday_list_name':'Calendario laboral 2026'})
    else:
        sundays=[]
        when=date(2026,1,1)
        while when.year==2026:
            if when.weekday()==6:sundays.append({'holiday_date':str(when),'description':'Descanso semanal','weekly_off':1})
            when+=timedelta(days=1)
        calendar=put('holiday-calendar','Holiday List',{'holiday_list_name':'Calendario laboral 2026','from_date':'2026-01-01','to_date':'2026-12-31','holidays':sundays},filters={'name':'Calendario laboral 2026'})
    put('company-holiday-assignment','Holiday List Assignment',{'applicable_for':'Company','assigned_to':COMPANY,'holiday_list':calendar,'from_date':'2026-01-01'},True,filters={'applicable_for':'Company','assigned_to':COMPANY,'holiday_list':calendar,'docstatus':1})
    # The original reference worker keeps its identity/history but gets a natural display name.
    for old in frappe.get_all('Employee',filters={'company':COMPANY,'first_name':'PRUEBA-MELISA'},pluck='name'):
        doc=frappe.get_doc('Employee',old)
        doc.first_name='Daniela';doc.middle_name='Marín';doc.last_name='Guzmán'
        doc.save();frappe.db.commit()
    employees=[]
    for i in range(40):
        name=person(300+i)
        first,last=name.split(' ',1)
        employees.append(put(f'employee-{i}','Employee',{'first_name':first,'last_name':last,'company':COMPANY,'status':'Active','gender':'Female' if i%2==0 else 'Male','date_of_birth':f'{1983+i%17}-{i%12+1:02d}-{i%23+1:02d}','date_of_joining':f'2025-{i%10+1:02d}-01','department':departments[i%7],'designation':titles[i%7],'branch':branches[i%3],'employment_type':'Full-time' if frappe.db.exists('Employment Type','Full-time') else None,'company_email':f'personal{i+1:02d}@melisa.example','holiday_list':calendar},filters={'company':COMPANY,'employee_name':name}))
    state['employees']=employees
    state['departments']=departments
    checkpoint()
    earning=put('salary-component-base','Salary Component',{'salary_component':'Sueldo ordinario','salary_component_abbr':'SUE','type':'Earning','depends_on_payment_days':0,'accounts':[{'company':COMPANY,'default_account':frappe.db.get_value('Account',{'company':COMPANY,'account_name':'Salary'},'name') or company.default_expense_account}]},filters={'name':'Sueldo ordinario'})
    transport=put('salary-component-transport','Salary Component',{'salary_component':'Auxilio de transporte','salary_component_abbr':'TRA','type':'Earning','depends_on_payment_days':0,'accounts':[{'company':COMPANY,'default_account':frappe.db.get_value('Account',{'company':COMPANY,'account_name':'Travel Expenses'},'name') or company.default_expense_account}]},filters={'name':'Auxilio de transporte'})
    structure=put('salary-structure','Salary Structure',{'name':'Planilla mensual','company':COMPANY,'currency':'NIO','is_active':'Yes','payroll_frequency':'Monthly','earnings':[{'salary_component':earning,'amount_based_on_formula':1,'formula':'base','depends_on_payment_days':0},{'salary_component':transport,'amount':500,'depends_on_payment_days':0}]},True,filters={'name':'Planilla mensual'})
    for i,employee in enumerate(employees):
        put(f'salary-assignment-{i}','Salary Structure Assignment',{'employee':employee,'company':COMPANY,'salary_structure':structure,'from_date':'2026-01-01','base':14000+(i%12)*1750,'currency':'NIO'},True,filters={'employee':employee,'salary_structure':structure,'from_date':'2026-01-01'})
    for day_offset in range(12):
        when=date(2026,11,2)+timedelta(days=day_offset)
        if when.weekday()>=5:continue
        for i,employee in enumerate(employees):
            put(f'attendance-{day_offset}-{i}','Attendance',{'employee':employee,'company':COMPANY,'attendance_date':str(when),'status':'Present','working_hours':8},True,filters={'employee':employee,'attendance_date':str(when),'docstatus':['!=',2]})
    payable=frappe.db.get_value('Account',{'company':COMPANY,'account_name':'Payroll Payable'},'name')
    assert payable
    for month in [9,10,11]:
        start=f'2026-{month:02d}-01';end=f'2026-{month:02d}-{monthrange(2026,month)[1]}'
        put(f'payroll-entry-{month}','Payroll Entry',{'company':COMPANY,'posting_date':end,'start_date':start,'end_date':end,'currency':'NIO','exchange_rate':1,'payroll_payable_account':payable,'cost_center':company.cost_center,'payroll_frequency':'Monthly','employees':[{'employee':emp} for emp in employees]})
        for i,employee in enumerate(employees):
            put(f'salary-slip-{month}-{i}','Salary Slip',{'employee':employee,'company':COMPANY,'salary_structure':structure,'posting_date':end,'start_date':start,'end_date':end,'payroll_frequency':'Monthly'},True,filters={'employee':employee,'start_date':start,'end_date':end,'docstatus':['!=',2]})
    leave=put('leave-type','Leave Type',{'leave_type_name':'Vacaciones programadas','max_leaves_allowed':30,'include_holiday':0},filters={'name':'Vacaciones programadas'})
    for i,employee in enumerate(employees):
        put(f'leave-allocation-{i}','Leave Allocation',{'employee':employee,'company':COMPANY,'leave_type':leave,'from_date':'2026-01-01','to_date':'2026-12-31','new_leaves_allocated':15},True,filters={'employee':employee,'leave_type':leave,'from_date':'2026-01-01','docstatus':['!=',2]})
    for i,employee in enumerate(employees[:10]):
        put(f'leave-request-{i}','Leave Application',{'employee':employee,'company':COMPANY,'leave_type':leave,'from_date':'2026-12-15','to_date':'2026-12-16','posting_date':'2026-12-01','status':'Open','description':'Descanso programado de fin de año','leave_approver':'Administrator'},filters={'employee':employee,'leave_type':leave,'from_date':'2026-12-15'})
    expense_account=frappe.db.get_value('Account',{'company':COMPANY,'account_name':'Travel Expenses'},'name') or company.default_expense_account
    expense_type=put('expense-type','Expense Claim Type',{'expense_type':'Viáticos y movilidad','accounts':[{'company':COMPANY,'default_account':expense_account}]},filters={'name':'Viáticos y movilidad'})
    for i,employee in enumerate(employees[:20]):
        put(f'expense-claim-{i}','Expense Claim',{'employee':employee,'company':COMPANY,'posting_date':'2026-11-20','currency':'NIO','exchange_rate':1,'cost_center':company.cost_center,'expenses':[{'expense_date':'2026-11-18','expense_type':expense_type,'description':'Transporte para visita comercial','amount':250+i*25,'sanctioned_amount':250+i*25,'default_account':expense_account,'cost_center':company.cost_center}]})
    state['payroll_scope']='Fictional standard gross payroll; no claim of statutory Nicaraguan localization.'
    finish('human_resources')
except Exception:
    fail('human_resources')
    raise
