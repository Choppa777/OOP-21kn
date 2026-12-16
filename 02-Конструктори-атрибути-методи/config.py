"""Задача 2.5 — клас Config."""


class Config:
    """Конфігурація з дефолтами класу та екземплярними перевизначеннями."""

    defaults: dict = {
        "theme": "light",
        "lang": "uk",
        "timeout": 30,
    }

    def __init__(self, **overrides) -> None:
        """Створює конфіг. overrides — значення екземпляра."""
        self._settings: dict = dict(overrides)

    def get(self, key: str):
        """Повертає значення екземпляра або дефолт класу."""
        if key in self._settings:
            return self._settings[key]
        if key in Config.defaults:
            return Config.defaults[key]
        raise KeyError(key)

    def set(self, key: str, value) -> None:
        """Встановлює значення лише для цього екземпляра."""
        self._settings[key] = value

    def __repr__(self) -> str:
        return f"Config({self._settings})"


def demo() -> None:
    c1 = Config(theme="dark")
    c2 = Config()
    print("c1 theme:", c1.get("theme"), "lang:", c1.get("lang"))
    print("c2 theme:", c2.get("theme"), "lang:", c2.get("lang"))
    c1.set("lang", "en")
    print("after c1.set lang=en:")
    print("c1 lang:", c1.get("lang"), "| c2 lang:", c2.get("lang"))


if __name__ == "__main__":
    demo()
