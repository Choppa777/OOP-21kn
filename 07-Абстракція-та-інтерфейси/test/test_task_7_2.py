"""Тести до задачі 7.2."""

import pytest

from task_7_2 import InventoryReport, Report, SalesReport


def test_cannot_create_report():
    with pytest.raises(TypeError):
        Report()


def test_sales_report():
    report = SalesReport({"pen": 20, "bag": 30})

    assert report.build() == "Sales report\npen: 20\nbag: 30\nTotal: 50"


def test_inventory_report_default_footer():
    report = InventoryReport({"pen": 5})

    assert report.build() == "Inventory report\npen: 5 pcs\nEnd of report"
