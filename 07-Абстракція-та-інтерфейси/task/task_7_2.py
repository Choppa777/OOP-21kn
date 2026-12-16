"""Задача 7.2 — Report, InventoryReport, SalesReport."""

from abc import ABC, abstractmethod

import pytest


class Report(ABC):
    """Report built from a header, rows and a footer."""

    def build(self) -> str:
        return "\n".join([self.header(), *self.rows(), self.footer()])

    @abstractmethod
    def header(self) -> str:
        pass

    @abstractmethod
    def rows(self) -> list[str]:
        pass

    def footer(self) -> str:
        return "End of report"


class InventoryReport(Report):
    """Report of products in a warehouse."""

    def __init__(self, items: dict[str, int]):
        self.items = dict(items)

    def header(self) -> str:
        return "Inventory report"

    def rows(self) -> list[str]:
        return [f"{name}: {count} pcs" for name, count in self.items.items()]


class SalesReport(Report):
    """Report of sales with the total sum."""

    def __init__(self, sales: dict[str, float]):
        self.sales = dict(sales)

    def header(self) -> str:
        return "Sales report"

    def rows(self) -> list[str]:
        return [f"{name}: {amount}" for name, amount in self.sales.items()]

    def footer(self) -> str:
        return f"Total: {sum(self.sales.values())}"


def demo() -> None:
    # sales report
    report = SalesReport({'pen': 20, 'bag': 30})
    print('report.build()', "->", report.build())

    # inventory report default footer
    report = InventoryReport({'pen': 5})
    print('report.build()', "->", report.build())


# --- тести ---

def test_cannot_create_report():
    with pytest.raises(TypeError):
        Report()


def test_sales_report():
    report = SalesReport({"pen": 20, "bag": 30})

    assert report.build() == "Sales report\npen: 20\nbag: 30\nTotal: 50"


def test_inventory_report_default_footer():
    report = InventoryReport({"pen": 5})

    assert report.build() == "Inventory report\npen: 5 pcs\nEnd of report"


if __name__ == "__main__":
    demo()
