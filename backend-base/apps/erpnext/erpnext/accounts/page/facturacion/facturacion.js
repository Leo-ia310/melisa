// Pantalla de Facturación: pestañas, lista y botones de acción.

frappe.pages["facturacion"].on_page_load = function (wrapper) {
	const page = frappe.ui.make_app_page({ parent: wrapper, title: "Facturación", single_column: true });
	wrapper.facturacion = new Facturacion(page);
};

frappe.pages["facturacion"].on_page_show = function (wrapper) {
	wrapper.facturacion && wrapper.facturacion.refresh();
};

const TABS = [
	["invoices", "Facturas"],
	["returns", "Devoluciones"],
	["reports", "Reportes"],
];

const REPORTS = [
	["Sales Register", "Libro de ventas", "Facturas del período con sus impuestos"],
	["Item-wise Sales Register", "Ventas por producto", "Cantidades y montos por artículo"],
	["Accounts Receivable", "Cuentas por cobrar", "Saldos pendientes por antigüedad"],
	["Accounts Receivable Summary", "Saldos por cliente", "Un renglón por cliente"],
	["General Ledger", "Libro mayor", "Movimientos contables"],
];

const STATUS = {
	Draft: ["Borrador", "gray"],
	Unpaid: ["Pendiente", "orange"],
	Paid: ["Pagada", "green"],
	"Partly Paid": ["Pago parcial", "yellow"],
	Overdue: ["Vencida", "red"],
	Return: ["Devolución", "gray"],
	"Credit Note Issued": ["Con nota de crédito", "gray"],
	Cancelled: ["Anulada", "red"],
};

// [id, texto, se habilita cuando...]
const ACTIONS = [
	["create", "Crear", () => frappe.model.can_create("Sales Invoice")],
	["edit", "Abrir", (d) => d],
	["submit", "Contabilizar", (d) => d && d.docstatus === 0],
	["print", "Imprimir", (d) => d],
	["cancel", "Anular", (d) => d && d.docstatus === 1],
	["pay", "Cobrar", (d) => d && d.docstatus === 1 && !d.is_return && !["Paid", "Credit Note Issued"].includes(d.status)],
	["return", "Devolución", (d) => d && d.docstatus === 1 && !d.is_return],
	["email", "Email", (d) => d && d.docstatus === 1],
	["duplicate", "Duplicar", (d) => d && frappe.model.can_create("Sales Invoice")],
	["exit", "Salir", () => true],
];

class Facturacion {
	constructor(page) {
		this.page = page;
		this.tab = "invoices";
		this.rows = [];
		this.selected = null;
		this.request = 0;
		this.make();
	}

	make() {
		this.$root = $(`
			<div class="factura-screen">
				<div class="factura-tabs" role="tablist"></div>
				<div class="factura-list">
					<div class="factura-filters">
						<input type="search" class="form-control input-sm" data-filter="search" placeholder="Buscar número, cliente o referencia">
						<label>Desde <input type="date" class="form-control input-sm" data-filter="from_date"></label>
						<label>Hasta <input type="date" class="form-control input-sm" data-filter="to_date"></label>
						<select class="form-control input-sm" data-filter="status" aria-label="Estado">
							<option value="">Todas</option>
							<option value="draft">Borradores</option>
							<option value="pending">Con saldo</option>
							<option value="overdue">Vencidas</option>
							<option value="paid">Pagadas</option>
							<option value="cancelled">Anuladas</option>
						</select>
						<select class="form-control input-sm" data-filter="company" aria-label="Empresa"></select>
					</div>
					<div class="factura-grid">
						<table>
							<thead><tr>
								<th>Número</th><th>Fecha</th><th>Cliente</th><th class="num">Monto</th><th>Estado</th>
								<th>Vence</th><th>Ref. cliente</th><th>Términos</th><th>Vendedor</th><th>Moneda</th>
							</tr></thead>
							<tbody></tbody>
						</table>
					</div>
					<div class="factura-summary">
						<span data-total="count"></span>
						<button type="button" class="btn btn-xs btn-default factura-more hidden">Ver más</button>
						<span data-total="total"></span>
						<span data-total="outstanding"></span>
					</div>
					<div class="factura-actions"></div>
				</div>
				<div class="factura-reports hidden"></div>
			</div>`).appendTo(this.page.main);

		TABS.forEach(([id, label]) => {
			$(`<button type="button" role="tab" data-tab="${id}">${label}</button>`)
				.appendTo(this.$root.find(".factura-tabs"))
				.on("click", () => this.show_tab(id));
		});
		ACTIONS.forEach(([id, label]) => {
			$(`<button type="button" class="btn ${id === "create" ? "btn-primary" : "btn-default"}" data-action="${id}">${label}</button>`)
				.appendTo(this.$root.find(".factura-actions"))
				.on("click", () => this[`action_${id}`](this.selected));
		});
		REPORTS.forEach(([report, label, help]) => {
			$(`<button type="button" class="factura-report"><strong>${label}</strong><span>${help}</span></button>`)
				.appendTo(this.$root.find(".factura-reports"))
				.on("click", () => {
					frappe.route_options = { company: this.filter("company") };
					frappe.set_route("query-report", report);
				});
		});

		this.$root.find("[data-filter]").on("change", () => this.refresh());
		this.$root.find('[data-filter="search"]').on("input", frappe.utils.debounce(() => this.refresh(), 300));
		this.$root.find(".factura-more").on("click", () => this.load(this.rows.length));
		this.$root.find("tbody")
			.on("click", "tr[data-name]", (e) => this.select($(e.currentTarget).data("name")))
			.on("dblclick", "tr[data-name]", () => this.action_edit(this.selected))
			.on("keydown", "tr[data-name]", (e) => {
				if (e.key === "Enter") this.action_edit(this.selected);
				if (e.key === " ") {
					e.preventDefault();
					this.select($(e.currentTarget).data("name"));
				}
			});

		const default_company = frappe.defaults.get_user_default("Company");
		frappe.db.get_list("Company", { pluck: "name", limit: 0 }).then((companies) => {
			const $company = this.$root.find('[data-filter="company"]');
			companies.forEach((name) => $("<option>").val(name).text(name).appendTo($company));
			$company.val(companies.includes(default_company) ? default_company : companies[0]);
			this.show_tab(this.tab);
		});
	}

	filter(name) {
		return this.$root.find(`[data-filter="${name}"]`).val();
	}

	show_tab(tab) {
		this.tab = tab;
		this.$root.find("[data-tab]").each((_, el) => {
			const active = el.dataset.tab === tab;
			$(el).toggleClass("active", active).attr("aria-selected", active);
		});
		this.$root.find(".factura-list").toggleClass("hidden", tab === "reports");
		this.$root.find(".factura-reports").toggleClass("hidden", tab !== "reports");
		this.refresh();
	}

	refresh() {
		if (this.tab !== "reports" && this.filter("company")) this.load(0);
	}

	load(start) {
		const request = ++this.request;
		frappe
			.call("erpnext.accounts.page.facturacion.facturacion.get_invoices", {
				company: this.filter("company"),
				is_return: this.tab === "returns" ? 1 : 0,
				search: this.filter("search"),
				from_date: this.filter("from_date"),
				to_date: this.filter("to_date"),
				status: this.filter("status"),
				start,
			})
			.then(({ message }) => {
				if (request !== this.request) return; // llegó una búsqueda más nueva
				this.rows = start ? this.rows.concat(message.rows) : message.rows;
				this.render(message);
			});
	}

	render({ count, total, outstanding, currency }) {
		const esc = (value) => frappe.utils.escape_html(value || "");
		const date = (value) => (value ? frappe.datetime.str_to_user(value) : "");
		const $body = this.$root.find("tbody").empty();

		this.rows.forEach((d) => {
			const [label, color] = STATUS[d.status] || [d.status, "gray"];
			$body.append(`
				<tr data-name="${esc(d.name)}" tabindex="0">
					<td>${esc(d.name)}</td><td>${date(d.posting_date)}</td><td>${esc(d.customer_name)}</td>
					<td class="num">${format_currency(d.grand_total, d.currency)}</td>
					<td><span class="indicator-pill ${color}">${esc(label)}</span></td>
					<td>${date(d.due_date)}</td><td>${esc(d.po_no)}</td><td>${esc(d.payment_terms_template)}</td>
					<td>${esc(d.seller)}</td><td>${esc(d.currency)}</td>
				</tr>`);
		});
		if (!this.rows.length) {
			$body.append(`<tr class="empty"><td colspan="10">No hay documentos con este filtro.</td></tr>`);
		}

		this.$root.find('[data-total="count"]').text(`${this.rows.length} de ${count} documentos`);
		this.$root.find('[data-total="total"]').html(`Total contabilizado: <strong>${format_currency(total, currency)}</strong>`);
		this.$root.find('[data-total="outstanding"]').html(`Por cobrar: <strong>${format_currency(outstanding, currency)}</strong>`);
		this.$root.find(".factura-more").toggleClass("hidden", this.rows.length >= count);
		this.select(this.selected && this.selected.name);
	}

	select(name) {
		this.selected = this.rows.find((d) => d.name === name) || null;
		if (this.selected) this.selected.is_return = this.tab === "returns" ? 1 : 0;
		this.$root.find("tbody tr").each((_, el) => {
			$(el).toggleClass("selected", !!this.selected && $(el).data("name") === this.selected.name);
		});
		ACTIONS.forEach(([id, , enabled]) => {
			this.$root.find(`[data-action="${id}"]`).prop("disabled", !enabled(this.selected));
		});
	}

	// --- Acciones ---

	get_doc(name) {
		return frappe.model.with_doc("Sales Invoice", name).then(() => frappe.get_doc("Sales Invoice", name));
	}

	open_mapped(method, args) {
		frappe.call({ method, args, freeze: true }).then(({ message }) => {
			const [doc] = frappe.model.sync(message);
			frappe.set_route("Form", doc.doctype, doc.name);
		});
	}

	action_create() {
		frappe.new_doc("Sales Invoice", { company: this.filter("company") });
	}

	action_edit(d) {
		d && frappe.set_route("Form", "Sales Invoice", d.name);
	}

	action_submit(d) {
		frappe.confirm(`¿Contabilizar la factura ${d.name}? Después solo se podrá anular.`, () => {
			this.get_doc(d.name)
				.then((doc) => frappe.call({ method: "frappe.client.submit", args: { doc }, freeze: true }))
				.then(() => this.reload_doc(d.name));
		});
	}

	action_cancel(d) {
		frappe.confirm(`¿Anular la factura ${d.name}? Se revertirá su asiento contable.`, () => {
			frappe
				.call({ method: "frappe.client.cancel", args: { doctype: "Sales Invoice", name: d.name }, freeze: true })
				.then(() => this.reload_doc(d.name));
		});
	}

	reload_doc(name) {
		frappe.model.remove_from_locals("Sales Invoice", name);
		this.refresh();
	}

	action_print(d) {
		frappe.set_route("print", "Sales Invoice", d.name);
	}

	action_pay(d) {
		this.open_mapped("erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry", {
			dt: "Sales Invoice",
			dn: d.name,
		});
	}

	action_return(d) {
		this.open_mapped("erpnext.accounts.doctype.sales_invoice.sales_invoice.make_sales_return", {
			source_name: d.name,
		});
	}

	action_email(d) {
		this.get_doc(d.name).then((doc) => {
			new frappe.views.CommunicationComposer({
				doc,
				subject: `Factura ${doc.name}`,
				recipients: doc.contact_email,
				attach_document_print: true,
			});
		});
	}

	action_duplicate(d) {
		this.get_doc(d.name).then((doc) => {
			const copy = frappe.model.copy_doc(doc);
			frappe.set_route("Form", "Sales Invoice", copy.name);
		});
	}

	action_exit() {
		frappe.set_route("");
	}
}
