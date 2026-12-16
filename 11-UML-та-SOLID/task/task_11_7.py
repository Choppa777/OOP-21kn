"""Задача 11.7 — Printer, Scanner, FaxSender, MultiFunction, OldPrinter…"""

from abc import ABC, abstractmethod


class Printer(ABC):
    """Can print documents."""

    @abstractmethod
    def print(self, document: str) -> str:
        pass


class Scanner(ABC):
    """Can scan documents."""

    @abstractmethod
    def scan(self) -> str:
        pass


class FaxSender(ABC):
    """Can send faxes."""

    @abstractmethod
    def fax(self, document: str, number: str) -> str:
        pass


class MultiFunction(Printer, Scanner, FaxSender):
    """Device that prints, scans and sends faxes."""

    def print(self, document: str) -> str:
        return f"Printing: {document}"

    def scan(self) -> str:
        return "Scanned document"

    def fax(self, document: str, number: str) -> str:
        return f"Fax to {number}: {document}"


class OldPrinter(Printer):
    """Printer that can only print."""

    def print(self, document: str) -> str:
        return f"Printing: {document}"


def run_print_job(printer: Printer, document: str) -> str:
    return printer.print(document)


def demo() -> None:
    # old printer has only print
    printer = OldPrinter()
    print('isinstance(printer, (Scanner, FaxSender))', "->", isinstance(printer, (Scanner, FaxSender)))
    print("hasattr(printer, 'scan')", "->", hasattr(printer, 'scan'))

    # multi function scans and faxes
    device = MultiFunction()
    print('device.scan()', "->", device.scan())
    print("device.fax('a', '123')", "->", device.fax('a', '123'))


# --- тести ---

def test_both_devices_print():
    for printer in (OldPrinter(), MultiFunction()):
        assert run_print_job(printer, "a") == "Printing: a"


def test_old_printer_has_only_print():
    printer = OldPrinter()

    assert not isinstance(printer, (Scanner, FaxSender))
    assert not hasattr(printer, "scan")


def test_multi_function_scans_and_faxes():
    device = MultiFunction()

    assert device.scan() == "Scanned document"
    assert device.fax("a", "123") == "Fax to 123: a"


if __name__ == "__main__":
    demo()
