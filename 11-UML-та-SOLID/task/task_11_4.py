"""Задача 11.4 — ReportData, Formatter, TextFormatter, CsvFormatter, Saver…"""

from abc import ABC, abstractmethod
from pathlib import Path


class ReportData:
    """Calculates statistics of values."""

    def __init__(self, values: list[float]):
        self.values = list(values)

    def sum(self) -> float:
        return sum(self.values)

    def avg(self) -> float:
        if not self.values:
            return 0.0

        return self.sum() / len(self.values)


class Formatter(ABC):
    """Turns report data into text."""

    @abstractmethod
    def format(self, data: ReportData) -> str:
        pass


class TextFormatter(Formatter):
    """Readable text."""

    def format(self, data: ReportData) -> str:
        return f"Sum: {data.sum()}\nAverage: {data.avg():.2f}"


class CsvFormatter(Formatter):
    """Comma separated values."""

    def format(self, data: ReportData) -> str:
        return f"sum,avg\n{data.sum()},{data.avg():.2f}"


class Saver(ABC):
    """Saves text of a report."""

    @abstractmethod
    def save(self, text: str):
        pass


class FileSaver(Saver):
    """Saves text to a file."""

    def __init__(self, path: str):
        self.path = Path(path)

    def save(self, text: str):
        self.path.write_text(text, encoding="utf-8")


class MemorySaver(Saver):
    """Keeps saved texts in memory."""

    def __init__(self):
        self.saved: list[str] = []

    def save(self, text: str):
        self.saved.append(text)


def export_report(data: ReportData, formatter: Formatter, saver: Saver):
    saver.save(formatter.format(data))


def demo() -> None:
    # statistics
    data = ReportData([1, 2, 3])
    print('(data.sum(), data.avg())', "->", (data.sum(), data.avg()))
    print('ReportData([]).avg()', "->", ReportData([]).avg())

    # text report is saved
    saver = MemorySaver()
    export_report(ReportData([1, 2]), TextFormatter(), saver)
    print('saver.saved', "->", saver.saved)

    # csv formatter
    text = CsvFormatter().format(ReportData([1, 2]))
    print('text', "->", text)


# --- тести ---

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


if __name__ == "__main__":
    demo()
