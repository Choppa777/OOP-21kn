"""Задача 2.10 — клас Registry."""


class Registry:
    """Реєстр усіх створених екземплярів на рівні класу."""

    _instances: list["Registry"] = []

    def __init__(self, name: str) -> None:
        """Створює запис і реєструє його."""
        self.name = name
        Registry._instances.append(self)

    @classmethod
    def all(cls) -> list["Registry"]:
        """Усі зареєстровані екземпляри."""
        return list(cls._instances)

    @classmethod
    def find(cls, name: str) -> "Registry | None":
        """Знаходить перший екземпляр з ім'ям name."""
        for inst in cls._instances:
            if inst.name == name:
                return inst
        return None

    @classmethod
    def clear(cls) -> None:
        """Очищає реєстр."""
        cls._instances.clear()

    def __repr__(self) -> str:
        return f"Registry({self.name!r})"


def demo() -> None:
    Registry.clear()
    r1 = Registry("alpha")
    r2 = Registry("beta")
    r3 = Registry("alpha")
    print("all:", Registry.all())
    print("find alpha:", Registry.find("alpha"))
    print("find gamma:", Registry.find("gamma"))
    Registry.clear()
    print("after clear:", Registry.all())


if __name__ == "__main__":
    demo()
