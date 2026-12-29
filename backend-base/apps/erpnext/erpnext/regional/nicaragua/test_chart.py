import json
import unittest
from pathlib import Path

from erpnext.regional.nicaragua.setup import CHART, DEFAULT_ACCOUNTS

ERPNEXT = Path(__file__).parents[2]
META = {"account_type", "account_category", "root_type", "is_group", "account_number", "tax_rate"}


def leaves(node):
	for name, child in node.items():
		if name in META:
			continue
		if set(child) - META:
			yield from leaves(child)
		else:
			yield name, child


class TestNicaraguaChart(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		accounts = ERPNEXT / "accounts"
		chart = json.loads(
			(accounts / "doctype/account/chart_of_accounts/verified/ni_catalogo_de_cuentas.json").read_text(
				encoding="utf-8"
			)
		)
		categories = json.loads(
			(accounts / "financial_report_template/account_categories.json").read_text(encoding="utf-8")
		)
		cls.name = chart["name"]
		cls.leaves = list(leaves(chart["tree"]))
		cls.categories = {c["account_category_name"] for c in categories}
		cls.roots = {c["account_category_name"]: c["root_type"] for c in categories}

	def test_every_account_has_a_known_category(self):
		self.assertEqual([n for n, a in self.leaves if a.get("account_category") not in self.categories], [])

	def test_names_are_unique(self):
		names = [n.lower() for n, _ in self.leaves]
		self.assertEqual(len(names), len(set(names)))

	def test_default_accounts_exist(self):
		self.assertEqual(self.name, CHART)
		self.assertEqual(set(DEFAULT_ACCOUNTS.values()) - {n for n, _ in self.leaves}, set())

	def test_templates_cover_every_category(self):
		used = {a["account_category"] for _, a in self.leaves}
		for folder, roots in (
			("niif_pymes_situacion_financiera", {"Asset", "Liability", "Equity"}),
			("niif_pymes_resultado_integral", {"Income", "Expense"}),
			("niif_pymes_flujos_de_efectivo", {"Asset", "Liability", "Equity", "Income", "Expense"}),
		):
			path = ERPNEXT / f"accounts/financial_report_template/{folder}/{folder}.json"
			formulas = " ".join(
				r.get("calculation_formula", "") for r in json.loads(path.read_text(encoding="utf-8"))["rows"]
			)
			needed = {c for c in used if self.roots[c] in roots}
			if folder != "niif_pymes_flujos_de_efectivo":
				missing = {c for c in needed if f'"{c}"' not in formulas}
			else:
				# ingresos y gastos entran completos por "root_type" en la primera fila
				missing = {c for c in needed if self.roots[c] not in ("Income", "Expense") and f'"{c}"' not in formulas}
			self.assertEqual(missing, set(), folder)
