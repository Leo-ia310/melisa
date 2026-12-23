"""Narrow SQLite dialect compatibility, preserving ERPNext accounting validation.

ERPNext 16.64.0 filters a non-aggregate outer CTE SELECT with HAVING.
SQLite rejects it. Filter its projected rows in an outer WHERE instead;
leave the ledger calculation, joins, values and transaction boundaries intact.
"""
from functools import lru_cache
import sqlglot
from sqlglot import expressions as exp
from sqlglot.errors import ParseError
from sqlglot.tokens import TokenType


@lru_cache(maxsize=512)
def normalize_sqlite_query(sql):
    sql = normalize_payment_ledger_query(sql)
    # Mixed MariaDB/SQLite quoting takes Frappe's conservative fallback path.
    # SQLite 3.46 provides IIF with the same 3-argument conditional semantics.
    # Replace ONLY a real IF function token; retain literals, comments and binds.
    if not isinstance(sql, str) or 'IF' not in sql.upper():
        return sql
    try:
        tokens = sqlglot.tokenize(sql, read='sqlite')
    except sqlglot.errors.TokenError:
        return sql
    replacements = []
    for index, token in enumerate(tokens[:-1]):
        if (token.text.upper() == 'IF' and tokens[index+1].token_type == TokenType.L_PAREN
                and sql[token.start:token.end+1].upper() == 'IF'):
            replacements.append((token.start, token.end+1, 'IIF'))
    for start, end, replacement in reversed(replacements):
        sql = sql[:start] + replacement + sql[end:]
    return sql


@lru_cache(maxsize=512)
def remove_mariadb_index_hints(sql):
    """Drop only FORCE INDEX(identifier[,identifier]) optimizer hints, not data."""
    if not isinstance(sql,str) or 'FORCE' not in sql.upper():
        return sql
    try:
        tokens=sqlglot.tokenize(sql,read='sqlite')
    except sqlglot.errors.TokenError:
        return sql
    replacements=[]
    for index,token in enumerate(tokens[:-3]):
        if index == 0 or tokens[index-1].token_type not in (TokenType.VAR,TokenType.IDENTIFIER):
            continue
        if sql[token.start:token.end+1].upper() != 'FORCE' or tokens[index+1].text.upper() != 'INDEX':
            continue
        if tokens[index+2].token_type != TokenType.L_PAREN:
            continue
        end=index+3
        while end<len(tokens) and tokens[end].token_type in (TokenType.VAR,TokenType.IDENTIFIER,TokenType.COMMA):
            end+=1
        if end>index+3 and end<len(tokens) and tokens[end].token_type == TokenType.R_PAREN:
            replacements.append((token.start,tokens[end].end+1))
    for start,end in reversed(replacements):
        sql=sql[:start]+sql[end:]
    return sql


@lru_cache(maxsize=512)
def normalize_payment_ledger_query(sql):
    if not isinstance(sql, str) or 'HAVING' not in sql.upper():
        return sql
    if 'vouchers' not in sql.lower() or 'outstanding' not in sql.lower():
        return sql
    try:
        query = sqlglot.parse_one(sql, read='sqlite')
    except ParseError:
        return sql  # Preserve the original failure, never suppress SQL errors.
    if not isinstance(query, exp.Select) or query.args.get('group') or query.args.get('order'):
        return sql
    having = query.args.get('having')
    if not having or not isinstance(having.this, (exp.GT, exp.LT)):
        return sql
    predicate = having.this
    if not isinstance(predicate.this, exp.Column) or predicate.this.table:
        return sql
    if predicate.this.name != 'outstanding_in_account_currency':
        return sql
    if not isinstance(predicate.expression, exp.Literal) or predicate.expression.this != '0':
        return sql
    with_clause = query.args.get('with_')
    if not with_clause or {cte.alias for cte in with_clause.expressions} != {'vouchers','outstanding'}:
        return sql
    aliases = {item.alias_or_name for item in query.expressions}
    if not {'invoice_amount','outstanding','outstanding_in_account_currency','paid_amount'} <= aliases:
        return sql
    if any(item.find(exp.AggFunc) for item in query.expressions):
        return sql
    inner = query.copy()
    inner.set('having', None)
    limit = inner.args.pop('limit', None)
    offset = inner.args.pop('offset', None)
    outer = exp.select('*').from_(inner.subquery('_melisa_payment_balances')).where(predicate.copy())
    if limit is not None:
        outer.set('limit', limit)
    if offset is not None:
        outer.set('offset', offset)
    return outer.sql(dialect='sqlite')
