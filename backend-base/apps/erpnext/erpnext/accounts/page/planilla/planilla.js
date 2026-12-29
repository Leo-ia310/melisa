{% include "erpnext/public/js/melisa/modulo.js" %}
{% include "erpnext/public/js/melisa/ajustes.js" %}

melisa.pagina("planilla", "Planilla", () => {
	const lista = (doctype) => () => frappe.set_route("List", doctype);
	return {
		pestanas: [
			{
				texto: "Planilla",
				tarjetas: [
					["Empleados", "Ficha de cada trabajador", lista("Employee"), "users"],
					["Asignar salario", "Sueldo base", lista("Salary Structure Assignment"), "banknote"],
					["Generar planilla", "Colillas del mes y asiento", lista("Payroll Entry"), "calculator"],
					["Colillas de pago", "", lista("Salary Slip")],
				],
			},
			{
				texto: "Configuración",
				tarjetas: [["Configurar planilla", "INSS, INATEC, IR y prestaciones", (p) => melisa.planilla(p.empresa), "settings"]],
			},
		],
	};
});
