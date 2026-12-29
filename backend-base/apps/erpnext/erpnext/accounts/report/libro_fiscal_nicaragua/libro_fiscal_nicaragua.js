frappe.query_reports["Libro Fiscal Nicaragua"] = {
	filters: [
		{ fieldname: "company", label: "Empresa", fieldtype: "Link", options: "Company", reqd: 1, default: frappe.defaults.get_user_default("Company") },
		{ fieldname: "tipo", label: "Libro", fieldtype: "Select", options: "Ventas\nCompras", default: "Ventas", reqd: 1 },
		{ fieldname: "from_date", label: "Desde", fieldtype: "Date", reqd: 1, default: frappe.datetime.month_start() },
		{ fieldname: "to_date", label: "Hasta", fieldtype: "Date", reqd: 1, default: frappe.datetime.month_end() },
	],
};
