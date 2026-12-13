
import sqlglot
from sqlglot import exp


def extract_table_metadata(query):

    parsed_query = sqlglot.parse_one(
        query,
        read="databricks"
    )

    tables = list(parsed_query.find_all(exp.Table))

    if not tables:
        raise ValueError("No physical table found in query")

    table = tables[0]

    return {
        "catalog": table.catalog or "",
        "schema": table.db or "",
        "table": table.name
    }
