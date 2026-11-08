import inspect
from unittest.mock import MagicMock, patch

from django.db.backends.base.operations import BaseDatabaseOperations

connection = MagicMock()
connection.alias = "default"
connection.features.can_rollback_ddl = True

ops = BaseDatabaseOperations(connection)

signature = inspect.signature(ops.execute_sql_flush)
print("SIGNATURE:", signature)

assert list(signature.parameters) == ["sql_list"]

sql = ["DELETE FROM example_table"]

with patch(
    "django.db.backends.base.operations.transaction.atomic"
) as atomic:
    ops.execute_sql_flush(sql)

    atomic.assert_called_once_with(
        using="default",
        savepoint=True
    )

cursor = connection.cursor.return_value.__enter__.return_value
cursor.execute.assert_called_once_with(sql[0])

print("ALIAS: default")
print("SQL EXECUTED:", sql[0])
print("ALL TESTS PASSED")
