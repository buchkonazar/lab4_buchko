"""Бібліотека rich: гарна таблиця в консолі."""
from rich.console import Console
from rich.table import Table


def rich_table(rows: list) -> None:
    """Виводить таблицю студентів з оцінками."""
    table = Table(title="Студенти")
    table.add_column("Ім'я")
    table.add_column("Оцінка", justify="right")
    for name, grade in rows:
        table.add_row(name, str(grade))
    Console().print(table)
