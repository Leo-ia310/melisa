// Diálogos de ajustes NIIF: calculan en el servidor y crean el asiento en borrador.
(() => {
	const esc = (v) => frappe.utils.escape_html(v == null ? "" : String(v));

	const cuenta = (empresa, fieldname, label) => ({
		fieldtype: "Link",
		options: "Account",
		fieldname,
		label,
		reqd: 1,
		get_query: () => ({ filters: { company: empresa, is_group: 0 } }),
	});
	const numero = (fieldname, label, description, reqd = 1) => ({ fieldtype: "Float", fieldname, label, description, reqd });

	const AJUSTES = {
		incobrables: {
			titulo: "Cuentas incobrables",
			campos: (e) => [
				numero("range0", "Tasa sobre cartera no vencida (%)", "Según la experiencia de cobro de la empresa", 0),
				numero("range1", "Tasa vencida 1 a 30 días (%)", "", 0),
				numero("range2", "Tasa vencida 31 a 60 días (%)", "", 0),
				numero("range3", "Tasa vencida 61 a 90 días (%)", "", 0),
				numero("range4", "Tasa vencida más de 90 días (%)", "", 0),
				cuenta(e, "gasto", "Cuenta de gasto"),
				cuenta(e, "estimacion", "Cuenta de estimación"),
			],
		},
		inventario: {
			titulo: "Inventario a valor neto realizable",
			campos: (e) => [
				numero("gastos_venta", "Gastos estimados para vender (% del precio)", "", 0),
				cuenta(e, "gasto", "Cuenta de pérdida"),
				cuenta(e, "estimacion", "Cuenta de estimación"),
			],
		},
		provision: {
			titulo: "Provisión",
			campos: (e) => [
				{ fieldtype: "Data", fieldname: "concepto", label: "Obligación", reqd: 1 },
				numero("monto", "Mejor estimación"),
				cuenta(e, "gasto", "Cuenta de gasto"),
				cuenta(e, "pasivo", "Cuenta de provisión"),
			],
		},
		diferido: {
			titulo: "Impuesto diferido",
			campos: (e) => [
				numero("tasa", "Tasa del impuesto (%)"),
				{
					fieldtype: "Table",
					fieldname: "partidas",
					label: "Diferencias temporarias",
					in_place_edit: true,
					data: [],
					fields: [
						{ fieldtype: "Data", fieldname: "concepto", label: "Partida", in_list_view: 1 },
						{ fieldtype: "Select", fieldname: "tipo", label: "Tipo", options: "Activo\nPasivo", default: "Activo", in_list_view: 1 },
						{ fieldtype: "Float", fieldname: "importe_libros", label: "En libros", in_list_view: 1 },
						{ fieldtype: "Float", fieldname: "base_fiscal", label: "Base fiscal", in_list_view: 1 },
					],
				},
				cuenta(e, "activo", "Activo por impuesto diferido"),
				cuenta(e, "pasivo", "Pasivo por impuesto diferido"),
				cuenta(e, "gasto", "Gasto (ingreso) por impuesto diferido"),
			],
		},
		arrendamiento: {
			titulo: "Arrendamiento financiero",
			campos: (e) => [
				{ fieldtype: "Data", fieldname: "concepto", label: "Bien arrendado", reqd: 1 },
				numero("cuota", "Cuota"),
				{ fieldtype: "Int", fieldname: "numero", label: "Número de cuotas", reqd: 1 },
				{ fieldtype: "Int", fieldname: "por_anio", label: "Cuotas por año", default: 12, reqd: 1 },
				numero("tasa", "Tasa de interés anual (%)", "La implícita del contrato o la incremental de la empresa"),
				{ fieldtype: "Check", fieldname: "anticipada", label: "Cuotas pagadas por adelantado" },
				cuenta(e, "activo", "Cuenta del bien"),
				cuenta(e, "pasivo", "Cuenta de la obligación"),
			],
		},
	};

	function tabla(columnas, filas) {
		const celda = (v, i) => {
			if (typeof v !== "number") return `<td>${esc(v)}</td>`;
			// la primera columna numérica es el número de cuota
			return `<td class="text-right">${i === 0 ? v : format_number(v, null, 2)}</td>`;
		};
		return `<div style="max-height: 240px; overflow: auto"><table class="table table-bordered table-sm">
			<thead><tr>${columnas.map((c) => `<th>${esc(c)}</th>`).join("")}</tr></thead>
			<tbody>${filas.map((f) => `<tr>${f.map(celda).join("")}</tr>`).join("")}</tbody></table></div>`;
	}

	function vista(r, moneda) {
		const partes = [];
		(r.avisos || []).forEach((a) => partes.push(`<p class="text-muted">${esc(a)}</p>`));
		if (r.columnas && r.filas.length) partes.push(tabla(r.columnas, r.filas));
		partes.push(r.resumen.map(([t, v]) => `<div>${esc(t)}: <strong>${format_currency(v, moneda)}</strong></div>`).join(""));
		partes.push(
			r.asiento.length
				? `<h6 class="mt-3">Asiento propuesto</h6>` +
						tabla(
							["Cuenta", "Debe", "Haber"],
							r.asiento.map((l) => [l.account, l.debit_in_account_currency, l.credit_in_account_currency])
						)
				: `<p class="mt-3">No hace falta asiento: el saldo ya es el requerido.</p>`
		);
		return partes.join("");
	}

	function abrir(tipo, empresa) {
		const ajuste = AJUSTES[tipo];
		const metodo = "erpnext.accounts.niif_ajustes.";
		const argumentos = () => {
			const v = dialogo.get_values();
			return v && { tipo, company: empresa, fecha: v.fecha, datos: v };
		};
		const dialogo = new frappe.ui.Dialog({
			title: `${ajuste.titulo}: ${empresa}`,
			size: "large",
			fields: [
				{ fieldtype: "Date", fieldname: "fecha", label: "Fecha del ajuste", default: frappe.datetime.get_today(), reqd: 1 },
				...ajuste.campos(empresa),
				{ fieldtype: "Button", fieldname: "calcular", label: "Calcular" },
				{ fieldtype: "HTML", fieldname: "resultado" },
			],
			primary_action_label: "Crear asiento en borrador",
			primary_action: () => {
				const args = argumentos();
				args &&
					frappe.call({ method: metodo + "crear_asiento", args, freeze: true }).then(({ message }) => {
						dialogo.hide();
						frappe.set_route("Form", "Journal Entry", message);
					});
			},
		});
		dialogo.fields_dict.calcular.$input.on("click", () => {
			const args = argumentos();
			args &&
				frappe.call({ method: metodo + "calcular", args, freeze: true }).then(({ message }) => {
					const moneda = frappe.get_doc(":Company", empresa)?.default_currency;
					dialogo.fields_dict.resultado.$wrapper.html(vista(message, moneda));
				});
		});
		dialogo.show();
		frappe.call(metodo + "cuentas_sugeridas", { tipo, company: empresa }).then(({ message }) => {
			Object.entries(message).forEach(([campo, valor]) => valor && dialogo.set_value(campo, valor));
		});
	}

	window.melisa.planilla = (empresa) => {
		const dialogo = new frappe.ui.Dialog({
			title: `Configurar planilla: ${empresa}`,
			fields: [
				{ fieldtype: "HTML", options: `<p class="text-muted">Crea los conceptos, la tabla de IR y la estructura salarial. Confirme las tasas antes de pagar.</p>` },
				{ fieldtype: "Int", fieldname: "anio", label: "Año", default: new Date().getFullYear(), reqd: 1 },
				{ fieldtype: "Check", fieldname: "grande", label: "La empresa tiene 50 trabajadores o más" },
				numero("inss_laboral", "INSS laboral (%)"),
				numero("inss_patronal", "INSS patronal (%)", "Vacío: 21.5 % o 22.5 % según el tamaño", 0),
			],
			primary_action_label: "Crear",
			primary_action: (valores) =>
				frappe
					.call({
						method: "erpnext.regional.nicaragua.nomina.configurar",
						args: { company: empresa, ...valores },
						freeze: true,
					})
					.then(({ message }) => {
						dialogo.hide();
						frappe.msgprint(
							`Planilla lista: ${esc(message.estructura)}. Al asignar el salario a cada empleado use la tabla "${esc(message.tabla)}" y la cuenta "${esc(message.cuenta_por_pagar)}".`
						);
					}),
		});
		dialogo.set_value("inss_laboral", 7);
		dialogo.show();
	};

	window.melisa.ajuste = abrir;
})();
