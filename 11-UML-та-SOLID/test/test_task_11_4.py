"""Тести до задачі 11.4."""

from task_11_4 import (
    export_report,
    CsvFormatter,
    TextFormatter,
    ReportData,
    FileSaver,
    MemorySaver,
)


def test_statistics():
    data = ReportData([1, 2, 3])

    assert (data.sum(), data.avg()) == (6, 2)
    assert ReportData([]).avg() == 0


def test_text_report_is_saved():
    saver = MemorySaver()

    export_report(ReportData([1, 2]), TextFormatter(), saver)

    assert saver.saved == ["Sum: 3\nAverage: 1.50"]


def test_csv_formatter():
    text = CsvFormatter().format(ReportData([1, 2]))

    assert text == "sum,avg\n3,1.50"


def test_file_saver(tmp_path):
    path = tmp_path / "report.txt"

    FileSaver(path).save("text")

    assert path.read_text(encoding="utf-8") == "text"
