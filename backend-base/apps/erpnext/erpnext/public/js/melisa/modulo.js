// Pantallas de módulo de MELISA: barra de módulos, pestañas, lista y botones de acción.
// Se incluye desde cada página; todo queda bajo window.melisa.
(() => {
	const ESTADOS = {
		Draft: ["Borrador", "gray"],
		Unpaid: ["Pendiente", "orange"],
		Paid: ["Pagada", "green"],
		"Partly Paid": ["Pago parcial", "yellow"],
		Overdue: ["Vencida", "red"],
		Return: ["Devolución", "gray"],
		"Credit Note Issued": ["Con nota de crédito", "gray"],
		"Debit Note Issued": ["Con nota de débito", "gray"],
		Cancelled: ["Anulada", "red"],
		Open: ["Abierta", "orange"],
		Submitted: ["Enviada", "blue"],
		Ordered: ["Aceptada", "green"],
		Expired: ["Vencida", "red"],
		Lost: ["Perdida", "gray"],
	};
	const ESTADOS_DOCUMENTO = [["Borrador", "gray"], ["Contabilizado", "green"], ["Anulado", "red"]];

	const FILTROS = {
		factura: [["draft", "Borradores"], ["pending", "Con saldo"], ["overdue", "Vencidas"], ["paid", "Pagadas"], ["cancelled", "Anuladas"]],
		documento: [["draft", "Borradores"], ["posted", "Contabilizados"], ["cancelled", "Anulados"]],
		activo: [["active", "Activos"], ["disabled", "Inactivos"]],
		producto: [["active", "Activos"], ["disabled", "Inactivos"], ["stock", "De inventario"], ["service", "Servicios"]],
	};

	const ESTILO = `
		.melisa-screen { display: flex; flex-direction: column; gap: var(--padding-sm); padding: var(--padding-sm) 0 var(--padding-lg); }
		.melisa-screen .hidden { display: none !important; }
		.melisa-tabs { display: flex; gap: 2px; border-bottom: 2px solid var(--primary); }
		.melisa-tabs button { flex: 1 1 0; border: 1px solid var(--border-color); border-bottom: 0; border-radius: var(--border-radius-md) var(--border-radius-md) 0 0; background: var(--subtle-fg); padding: 9px 6px; color: var(--text-muted); font-weight: 700; }
		.melisa-tabs button.active { background: var(--card-bg); color: var(--text-color); border-color: var(--primary); box-shadow: inset 0 3px 0 var(--primary); }
		.melisa-list { display: flex; flex-direction: column; gap: var(--padding-sm); }
		.melisa-filters { display: flex; flex-wrap: wrap; gap: var(--padding-sm); align-items: center; }
		.melisa-filters label { display: flex; gap: 6px; align-items: center; margin: 0; color: var(--text-muted); }
		.melisa-filters .form-control { width: auto; }
		.melisa-filters [data-filter="search"] { flex: 1 1 240px; }
		.melisa-body { display: flex; gap: var(--padding-sm); align-items: stretch; }
		.melisa-grid { flex: 1; min-width: 0; height: calc(100vh - 400px); min-height: 220px; overflow: auto; border: 1px solid var(--border-color); border-radius: var(--border-radius-md); background: var(--card-bg); }
		.melisa-side { width: 290px; overflow: auto; height: calc(100vh - 400px); min-height: 220px; border: 1px solid var(--border-color); border-radius: var(--border-radius-md); background: var(--card-bg); padding: var(--padding-sm); }
		.melisa-side h5 { text-align: center; margin: 0 0 6px; }
		.melisa-side table { width: 100%; font-size: var(--text-sm); }
		.melisa-side td { padding: 3px 4px; border-bottom: 1px solid var(--border-color); }
		@media (max-width: 900px) { .melisa-side { display: none; } .melisa-tabs { overflow-x: auto; } .melisa-tabs button { flex: 0 0 auto; } }
		.melisa-grid table { width: 100%; white-space: nowrap; }
		.melisa-grid th { position: sticky; top: 0; background: var(--subtle-fg); color: var(--text-muted); font-weight: 600; }
		.melisa-grid th, .melisa-grid td { padding: 6px 8px; border-bottom: 1px solid var(--border-color); }
		.melisa-grid .num { text-align: right; font-variant-numeric: tabular-nums; }
		.melisa-grid tbody tr[data-name] { cursor: pointer; }
		.melisa-grid tbody tr[data-name]:hover { background: var(--subtle-fg); }
		.melisa-grid tbody tr.selected, .melisa-grid tbody tr.selected:hover { background: var(--highlight-color); box-shadow: inset 3px 0 0 var(--primary); }
		.melisa-grid tr.empty td { text-align: center; color: var(--text-muted); padding: 40px; }
		.melisa-grid tr.grupo td { font-weight: 700; }
		.melisa-summary { display: flex; flex-wrap: wrap; gap: var(--padding-lg); align-items: center; color: var(--text-muted); }
		.melisa-summary .totals { display: flex; flex-wrap: wrap; gap: var(--padding-lg); margin-left: auto; }
		.melisa-summary strong { color: var(--text-color); }
		.melisa-actions { display: flex; flex-wrap: wrap; gap: 6px; }
		.melisa-actions button, .melisa-card { border: 1px solid var(--border-color); border-radius: var(--border-radius-md); background: var(--card-bg); color: var(--text-color); }
		.melisa-actions button { display: flex; flex-direction: column; align-items: center; gap: 4px; min-width: 92px; padding: 8px 10px; font-size: var(--text-sm); font-weight: 600; }
		.melisa-actions button:hover:enabled, .melisa-card:hover { border-color: var(--primary); }
		.melisa-actions button:disabled { opacity: .4; }
		.melisa-actions [data-exit] { margin-left: auto; }
		.melisa-cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(170px, 1fr)); gap: var(--padding-md); padding-top: var(--padding-sm); }
		.melisa-card { display: flex; flex-direction: column; align-items: center; gap: 6px; text-align: center; padding: var(--padding-md) var(--padding-sm); }
		.melisa-card span { color: var(--text-muted); font-size: var(--text-sm); }
	`;

	const esc = (value) => frappe.utils.escape_html(value == null ? "" : String(value));

	const icono = (nombre) => frappe.utils.icon(nombre, "md");

	function tarjetas($destino, lista) {
		lista.forEach(({ titulo, ayuda, abrir, figura }) => {
			$(`<button type="button" class="melisa-card">${icono(figura || "file-text")}<strong>${titulo}</strong><span>${ayuda || ""}</span></button>`)
				.appendTo($destino)
				.on("click", abrir);
		});
	}

	// --- Acciones sobre documentos ---

	const cargar = (doctype, name) => frappe.model.with_doc(doctype, name).then(() => frappe.get_doc(doctype, name));

	const abrir_generado = (method, args) =>
		frappe.call({ method, args, freeze: true }).then(({ message }) => {
			const [doc] = frappe.model.sync(message);
			frappe.set_route("Form", doc.doctype, doc.name);
		});

	const informe = (nombre, opciones) => {
		frappe.route_options = opciones;
		frappe.set_route("query-report", nombre);
	};

	const crear = (doctype, valores, texto = "Crear") => ({
		figura: "file-plus",
		texto,
		primario: true,
		libre: true,
		cuando: () => frappe.model.can_create(doctype),
		hacer: (_, pantalla) => frappe.new_doc(doctype, valores ? valores(pantalla) : {}),
	});

	const abrir = (doctype) => ({ texto: "Modificar", figura: "square-pen", abrir: true, hacer: (d) => frappe.set_route("Form", doctype, d.name) });

	const duplicar = (doctype) => ({
		texto: "Duplicar", figura: "copy",
		cuando: () => frappe.model.can_create(doctype),
		hacer: (d) =>
			cargar(doctype, d.name).then((doc) => {
				const copia = frappe.model.copy_doc(doc);
				frappe.set_route("Form", doctype, copia.name);
			}),
	});

	const imprimir = (doctype) => ({ texto: "Imprimir", figura: "printer", hacer: (d) => frappe.set_route("print", doctype, d.name) });

	const contabilizar = (doctype) => ({
		texto: "Contabilizar", figura: "check-check",
		cuando: (d) => d.docstatus === 0,
		hacer: (d, pantalla) =>
			frappe.confirm(`¿Contabilizar ${esc(d.name)}? Después solo se podrá anular.`, () =>
				cargar(doctype, d.name)
					.then((doc) => frappe.call({ method: "frappe.client.submit", args: { doc }, freeze: true }))
					.then(() => pantalla.recargar(doctype, d.name))
			),
	});

	const anular = (doctype) => ({
		texto: "Anular", figura: "trash-2",
		cuando: (d) => d.docstatus === 1,
		hacer: (d, pantalla) =>
			frappe.confirm(`¿Anular ${esc(d.name)}? Se revertirán sus movimientos.`, () =>
				frappe
					.call({ method: "frappe.client.cancel", args: { doctype, name: d.name }, freeze: true })
					.then(() => pantalla.recargar(doctype, d.name))
			),
	});

	const con_saldo = (d) => d.docstatus === 1 && !d.is_return && !["Paid", "Credit Note Issued", "Debit Note Issued"].includes(d.status);

	const pagar = (doctype, texto) => ({
		figura: "banknote",
		texto,
		cuando: con_saldo,
		hacer: (d) =>
			abrir_generado("erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry", {
				dt: doctype,
				dn: d.name,
			}),
	});

	const devolver = (doctype, carpeta) => ({
		texto: "Devolución", figura: "undo-2",
		cuando: (d) => d.docstatus === 1 && !d.is_return,
		hacer: (d) =>
			abrir_generado(`erpnext.accounts.doctype.${carpeta}.${carpeta}.make_${carpeta === "sales_invoice" ? "sales_return" : "debit_note"}`, {
				source_name: d.name,
			}),
	});

	const correo = (doctype, titulo) => ({
		texto: "Correo", figura: "mail",
		cuando: (d) => d.docstatus === 1,
		hacer: (d) =>
			cargar(doctype, d.name).then((doc) => {
				new frappe.views.CommunicationComposer({
					doc,
					subject: `${titulo} ${doc.name}`,
					recipients: doc.contact_email,
					attach_document_print: true,
				});
			}),
	});

	// el formulario de pago borra el tercero al fijar su tipo: se asigna después
	const pago = (texto, tipo_pago, tipo) => ({
		texto,
		figura: "banknote",
		cuando: () => frappe.model.can_create("Payment Entry"),
		hacer: (d, pantalla) =>
			frappe
				.new_doc("Payment Entry", { company: pantalla.empresa, payment_type: tipo_pago })
				.then(() => frappe.after_ajax())
				.then(() => cur_frm.set_value("party_type", tipo))
				.then(() => cur_frm.set_value("party", d.name)),
	});

	// no se borra: se desactiva y conserva su historial
	const retirar = (doctype) => ({
		texto: "Retirar",
		figura: "archive",
		cuando: (d) => !d.disabled && frappe.model.can_write(doctype),
		hacer: (d, pantalla) =>
			frappe.confirm(`¿Retirar ${esc(d.name)}? Dejará de ofrecerse, sin borrar su historial.`, () =>
				frappe.db.set_value(doctype, d.name, "disabled", 1).then(() => pantalla.recargar(doctype, d.name))
			),
	});

	const acciones_documento = (doctype, valores) => [
		crear(doctype, valores),
		abrir(doctype),
		contabilizar(doctype),
		imprimir(doctype),
		anular(doctype),
		duplicar(doctype),
	];

	// documento que consulta cada vista: sin permiso de lectura no se muestra la pestaña
	const DOCUMENTO_DE_VISTA = {
		cotizaciones_venta: "Quotation",
		cotizaciones_compra: "Supplier Quotation",
		cuentas: "Account",
		facturas: "Sales Invoice",
		devoluciones_venta: "Sales Invoice",
		compras: "Purchase Invoice",
		devoluciones_compra: "Purchase Invoice",
		clientes: "Customer",
		proveedores: "Supplier",
		cobros: "Payment Entry",
		pagos: "Payment Entry",
		movimientos_dinero: "Payment Entry",
		productos: "Item",
		movimientos_inventario: "Stock Entry",
		cuentas_dinero: "Account",
		asientos: "Journal Entry",
	};

	// --- Pantalla ---

	class Pantalla {
		constructor(page, config) {
			this.config = config;
			this.filas = [];
			this.seleccion = null;
			this.pedido = 0;
			frappe.dom.set_style(ESTILO, "melisa-estilo");
			this.$root = $(`<div class="melisa-screen"></div>`).appendTo(page.main);
			this.$tabs = $(`<div class="melisa-tabs" role="tablist"></div>`).appendTo(this.$root);
			this.$cuerpo = $(`<div></div>`).appendTo(this.$root);
			config.pestanas = config.pestanas.filter(
				(p) => !p.vista || frappe.model.can_read(DOCUMENTO_DE_VISTA[p.vista])
			);
			config.pestanas.forEach((pestana, i) => {
				$(`<button type="button" role="tab">${pestana.texto}</button>`)
					.appendTo(this.$tabs)
					.on("click", () => this.mostrar(i));
			});
			this.lista_empresas().then(() => this.mostrar(0));
		}

		lista_empresas() {
			const preferida = frappe.defaults.get_user_default("Company");
			// Reutilizar solo la lista de empresas durante 30 s; las operaciones se
			// consultan siempre al servidor y conservan permisos y saldos actuales.
			if (!frappe._melisa_empresas || Date.now() > frappe._melisa_empresas.hasta) {
				const entrada = { hasta: Date.now() + 30000 };
				entrada.pedido = frappe.db.get_list("Company", { pluck: "name", limit: 0 }).catch((error) => {
					if (frappe._melisa_empresas === entrada) delete frappe._melisa_empresas;
					throw error;
				});
				frappe._melisa_empresas = entrada;
			}
			return frappe._melisa_empresas.pedido.then((empresas) => {
				this.empresas = empresas;
				this.empresa = empresas.includes(preferida) ? preferida : empresas[0];
			});
		}

		mostrar(indice) {
			this.pestana = this.config.pestanas[indice];
			this.filas = [];
			this.seleccion = null;
			this.pedido++;
			this.$tabs.children().each((i, el) => {
				$(el).toggleClass("active", i === indice).attr("aria-selected", i === indice);
			});
			this.$cuerpo.empty();
			if (this.pestana.tarjetas) {
				const $cards = $(`<div class="melisa-cards"></div>`).appendTo(this.$cuerpo);
				tarjetas(
					$cards,
					this.pestana.tarjetas.map(([titulo, ayuda, destino, figura]) => ({ titulo, ayuda, figura, abrir: () => destino(this) }))
				);
			} else {
				this.armar_lista();
				this.actualizar();
			}
		}

		armar_lista() {
			const p = this.pestana;
			const $lista = $(`
				<div class="melisa-list">
					<div class="melisa-filters">
						<input type="search" class="form-control input-sm" data-filter="search" placeholder="Buscar">
						${p.fechas ? `<label>Desde <input type="date" class="form-control input-sm" data-filter="from_date"></label>
						<label>Hasta <input type="date" class="form-control input-sm" data-filter="to_date"></label>` : ""}
						${p.filtro ? `<select class="form-control input-sm" data-filter="status" aria-label="Estado">
							<option value="">Todos</option>
							${FILTROS[p.filtro].map(([v, t]) => `<option value="${v}">${t}</option>`).join("")}
						</select>` : ""}
						<select class="form-control input-sm" data-filter="company" aria-label="Empresa"></select>
					</div>
					<div class="melisa-body"><div class="melisa-grid"><table>
						<thead><tr>${p.columnas.map((c) => `<th class="${c.tipo === "dinero" || c.tipo === "numero" ? "num" : ""}">${c.texto}</th>`).join("")}</tr></thead>
						<tbody></tbody>
					</table></div>${p.lateral ? `<aside class="melisa-side"></aside>` : ""}</div>
					<div class="melisa-summary">
						<span data-count></span>
						<button type="button" class="btn btn-xs btn-default hidden" data-more>Ver más</button>
						<span class="totals"></span>
					</div>
					<div class="melisa-actions"></div>
				</div>`).appendTo(this.$cuerpo);

			const $empresa = $lista.find('[data-filter="company"]');
			this.empresas.forEach((e) => $("<option>").val(e).text(e).appendTo($empresa));
			$empresa.val(this.empresa).on("change", () => (this.empresa = $empresa.val()));

			p.acciones.forEach((accion) => {
				accion.$boton = $(`<button type="button">${icono(accion.figura || "file-text")}<span>${accion.texto}</span></button>`)
					.appendTo($lista.find(".melisa-actions"))
					.on("click", () => accion.hacer(this.seleccion, this));
			});
			$(`<button type="button" data-exit>${icono("log-out")}<span>Salir</span></button>`)
				.appendTo($lista.find(".melisa-actions"))
				.on("click", () => frappe.set_route("inicio"));

			$lista.find("[data-filter]").on("change", () => this.actualizar());
			$lista.find('[data-filter="search"]').on("input", frappe.utils.debounce(() => this.actualizar(), 300));
			$lista.find("[data-more]").on("click", () => this.cargar(this.filas.length));
			$lista.find("tbody")
				.on("click", "tr[data-name]", (e) => this.seleccionar($(e.currentTarget).attr("data-name")))
				.on("dblclick", "tr[data-name]", () => this.abrir_seleccion())
				.on("keydown", "tr[data-name]", (e) => {
					if (e.key === "Enter") this.abrir_seleccion();
					if (e.key === " ") {
						e.preventDefault();
						this.seleccionar($(e.currentTarget).attr("data-name"));
					}
				});
			this.seleccionar(null);
		}

		abrir_seleccion() {
			const accion = this.pestana.acciones.find((a) => a.abrir);
			accion && this.seleccion && accion.hacer(this.seleccion, this);
		}

		filtro(nombre) {
			return this.$cuerpo.find(`[data-filter="${nombre}"]`).val();
		}

		actualizar() {
			if (this.pestana && !this.pestana.tarjetas && this.empresa) this.cargar(0);
		}

		recargar(doctype, name) {
			frappe.model.remove_from_locals(doctype, name);
			this.actualizar();
		}

		cargar(inicio) {
			const pedido = ++this.pedido;
			const periodo = this.pestana.tercero;
			frappe
				.call(periodo ? "erpnext.accounts.melisa.saldos_por_periodo" : "erpnext.accounts.melisa.get_view", periodo ? { company: this.empresa, tipo: periodo } : {
					view: this.pestana.vista,
					company: this.empresa,
					search: this.filtro("search"),
					from_date: this.filtro("from_date"),
					to_date: this.filtro("to_date"),
					status: this.filtro("status"),
					start: inicio,
				})
				.then(({ message }) => {
					if (pedido !== this.pedido) return; // llegó una búsqueda más nueva
					this.filas = inicio ? this.filas.concat(message.rows) : message.rows;
					this.pintar(message);
				});
		}

		celda(d, columna, moneda) {
			const valor = d[columna.campo];
			if (columna.tipo === "fecha") return `<td>${valor ? frappe.datetime.str_to_user(valor) : ""}</td>`;
			if (columna.tipo === "dinero") {
				const texto = valor == null ? "" : format_currency(valor, d[columna.moneda] || moneda);
				return `<td class="num">${texto}</td>`;
			}
			if (columna.tipo === "numero") return `<td class="num">${valor == null ? "" : format_number(valor, null, 2)}</td>`;
			if (columna.tipo === "estado") {
				const [texto, color] = d.status
			? ESTADOS[d.status] || [__(d.status), "gray"]
					: d.disabled !== undefined
						? d.disabled ? ["Inactivo", "gray"] : ["Activo", "green"]
						: ESTADOS_DOCUMENTO[d.docstatus];
				return `<td><span class="indicator-pill ${color}">${esc(texto)}</span></td>`;
			}
			return `<td>${esc(columna.traducir && valor ? __(valor) : valor)}</td>`;
		}

		pintar({ count, totals, currency }) {
			const p = this.pestana;
			const $body = this.$cuerpo.find("tbody").empty();
			$body.html(this.filas.map((d) => (
					`<tr data-name="${esc(d.name)}" tabindex="0" class="${d.is_group ? "grupo" : ""}">${p.columnas.map((c) => this.celda(d, c, currency)).join("")}</tr>`
			)).join(""));
			if (!this.filas.length) {
				$body.append(`<tr class="empty"><td colspan="${p.columnas.length}">No hay registros con este filtro.</td></tr>`);
			}
			this.$cuerpo.find("[data-count]").text(`${this.filas.length} de ${count} registros`);
			this.$cuerpo.find(".totals").html(
				totals.map(([texto, monto]) => `<span>${texto}: <strong>${format_currency(monto, currency)}</strong></span>`).join("")
			);
			this.$cuerpo.find("[data-more]").toggleClass("hidden", this.filas.length >= count);
			this.seleccionar(this.seleccion && this.seleccion.name);
		}

		pintar_estado() {
			const tipo = this.pestana.lateral;
			if (!tipo) return;
			const $lado = this.$cuerpo.find(".melisa-side");
			const elegido = this.seleccion && this.seleccion.name;
			if (!elegido) {
				$lado.html(`<h5>Estado de cuenta</h5><p class="text-muted">Seleccione una fila.</p>`);
				return;
			}
			frappe
				.call("erpnext.accounts.melisa.estado_de_cuenta", { company: this.empresa, tipo, tercero: elegido })
				.then(({ message }) => {
					if (!this.seleccion || this.seleccion.name !== elegido) return;
					const filas = message.map(
						(d) => `<tr><td>${d.due_date ? frappe.datetime.str_to_user(d.due_date) : ""}</td><td>${esc(d.name)}</td>
							<td class="text-right">${format_currency(d.outstanding_amount, d.party_account_currency)}</td></tr>`
					);
					$lado.html(`<h5>Estado de cuenta</h5><p><b>${esc(elegido)}</b></p>
						<table><tbody>${filas.join("") || `<tr><td>Sin documentos pendientes.</td></tr>`}</tbody></table>`);
				});
		}

		seleccionar(name) {
			const anterior = this.seleccion && this.seleccion.name;
			this.seleccion = this.filas.find((d) => d.name === name) || null;
			if (!anterior || anterior !== name) this.pintar_estado();
			this.$cuerpo.find("tbody tr").each((_, el) => {
				$(el).toggleClass("selected", !!this.seleccion && el.dataset.name === this.seleccion.name);
			});
			this.pestana.acciones.forEach((accion) => {
				let activo = accion.libre ? true : !!this.seleccion;
				if (activo && accion.cuando) activo = !!accion.cuando(this.seleccion);
				accion.$boton && accion.$boton.prop("disabled", !activo);
			});
		}
	}

	function pagina(nombre, titulo, config) {
		frappe.pages[nombre].on_page_load = (wrapper) => {
			const page = frappe.ui.make_app_page({ parent: wrapper, title: titulo, single_column: true });
			wrapper.pantalla = new Pantalla(page, { modulo: nombre, ...config() });
		};
		frappe.pages[nombre].on_page_show = (wrapper) => wrapper.pantalla && wrapper.pantalla.actualizar();
	}

	window.melisa = {
		pagina, tarjetas, ESTILO, icono, cargar,
		crear, abrir, duplicar, imprimir, contabilizar, anular, pagar, devolver, correo,
		acciones_documento, informe, con_saldo, pago, retirar,
	};
})();
