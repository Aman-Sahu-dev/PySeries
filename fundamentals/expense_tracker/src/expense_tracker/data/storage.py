import sqlite_utils


class Storage:
    def __init__(self, db_path: str = "expenses.db") -> None:
        self.db = sqlite_utils.Database(db_path)
        self.expenses = self.db["expenses"]

    def add(self, data: dict) -> int:
        return self.expenses.insert(data, pk="id").last_pk

    def list_all(self, category: str | None = None) -> list[dict]:
        if not self.expenses.exists():
            return []
        where = "category = ?" if category else None
        params = [category] if category else []
        return list(self.expenses.rows_where(where, params, order_by="date desc, id desc"))

    def update(self, expense_id: int, data: dict) -> None:
        self.expenses.update(expense_id, data)

    def delete(self, expense_id: int) -> None:
        self.expenses.delete(expense_id)

    def summary(self) -> list[dict]:
        if not self.expenses.exists():
            return []
        return list(
            self.db.query(
                "SELECT category, COUNT(*) AS count, SUM(amount) AS total "
                "FROM expenses GROUP BY category ORDER BY total DESC"
            )
        )
