import sqlite3
import unittest
from melisa_sqlite import normalize_payment_ledger_query as normalize
from melisa_sqlite import normalize_sqlite_query
from melisa_sqlite import remove_mariadb_index_hints

QUERY = '''WITH vouchers AS (SELECT id, amount FROM ledger WHERE id != ?),
outstanding AS (SELECT id, amount FROM ledger)
SELECT vouchers.id, vouchers.amount AS invoice_amount,
outstanding.amount AS outstanding, outstanding.amount AS outstanding_in_account_currency,
(vouchers.amount-outstanding.amount) AS paid_amount
FROM vouchers LEFT JOIN outstanding ON vouchers.id=outstanding.id
WHERE vouchers.id > ? HAVING outstanding_in_account_currency {operator} 0 LIMIT ?'''

class CompatibilityTest(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.db.execute('CREATE TABLE ledger (id INTEGER, amount NUMERIC)')
        self.db.executemany('INSERT INTO ledger VALUES (?,?)', [(1,300),(2,0),(3,-50),(4,None),(5,1000.25)])
    def tearDown(self):
        self.db.close()
    def test_positive_references_and_parameter_order(self):
        original = QUERY.format(operator='>')
        with self.assertRaisesRegex(sqlite3.OperationalError, 'HAVING'):
            self.db.execute(original, (99,0,10)).fetchall()
        rows = self.db.execute(normalize(original), (99,0,10)).fetchall()
        self.assertEqual([row[0] for row in rows], [1,5])
        self.assertEqual([row[3] for row in rows], [300,1000.25])
        self.assertEqual(self.db.execute(normalize(original), (1,0,1)).fetchall()[0][0], 5)
    def test_negative_references(self):
        rows = self.db.execute(normalize(QUERY.format(operator='<')), (99,0,10)).fetchall()
        self.assertEqual(rows, [(3,-50,-50,-50,0)])
    def test_other_having_queries_are_unchanged(self):
        for query in ['SELECT id,SUM(amount) FROM ledger GROUP BY id HAVING SUM(amount)>0',
                      'SELECT amount FROM ledger HAVING amount>0',
                      QUERY.format(operator='>='),
                      QUERY.format(operator='>').replace('HAVING', 'GROUP BY vouchers.id HAVING')]:
            self.assertEqual(normalize(query), query)
    def test_if_preserves_null_truth_and_bound_parameters(self):
        query = normalize_sqlite_query('SELECT IF(?, ?, ?)')
        for value, expected in [(None,9),(0,9),(-1,7),(2,7),('1',7),('text',9)]:
            self.assertEqual(self.db.execute(query,(value,7,9)).fetchone(), (expected,))
    def test_if_does_not_change_literals_or_comments(self):
        query = "SELECT IF(1,2,3), 'IF(1,2,3)' /* IF(0,4,5) */"
        normalized = normalize_sqlite_query(query)
        self.assertIn("'IF(1,2,3)'", normalized)
        self.assertIn('/* IF(0,4,5) */', normalized)
        self.assertEqual(self.db.execute(normalized).fetchone(), (2,'IF(1,2,3)'))
    def test_force_index_hint_does_not_change_rows_or_bindings(self):
        query='SELECT id,amount FROM ledger FORCE INDEX ("some_index") WHERE id>? ORDER BY id'
        rows=self.db.execute(remove_mariadb_index_hints(query),(2,)).fetchall()
        self.assertEqual(rows,[(3,-50),(4,None),(5,1000.25)])
        total=self.db.execute(remove_mariadb_index_hints('SELECT SUM(amount) FROM ledger FORCE INDEX ("some_index")')).fetchone()[0]
        self.assertEqual(total,1250.25)
        literal="SELECT 'FORCE INDEX (fake)' FROM ledger"
        self.assertEqual(remove_mariadb_index_hints(literal),literal)

if __name__ == '__main__':
    unittest.main(verbosity=2)
