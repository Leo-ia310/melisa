frappe.query_reports["Declaracion Mensual Nicaragua"] = {
	filters: [
		{ fieldname: "company", label: "Empresa", fieldtype: "Link", options: "Company", reqd: 1, default: frappe.defaults.get_user_default("Company") },
		{ fieldname: "from_date", label: "Desde", fieldtype: "Date", reqd: 1, default: frappe.datetime.month_start() },
		{ fieldname: "to_date", label: "Hasta", fieldtype: "Date", reqd: 1, default: frappe.datetime.month_end() },
		// 1 %, 2 % o 3 % según la categoría del contribuyente
		{ fieldname: "tasa_pmd", label: "Tasa de anticipo / PMD (%)", fieldtype: "Float", default: 1 },
		{ fieldname: "tasa_imi", label: "Tasa municipal (%)", fieldtype: "Float", default: 1 },
	],
};
