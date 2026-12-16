"""Задача 2.4 — клас MathUtils (лише статичні методи)."""


class MathUtils:
    """Набір математичних утиліт (статичні методи)."""

    @staticmethod
    def gcd(a: int, b: int) -> int:
        """Найбільший спільний дільник (евклідів алгоритм)."""
        a, b = abs(a), abs(b)
        while b:
            a, b = b, a % b
        return a

    @staticmethod
    def is_prime(n: int) -> bool:
        """Чи є n простим числом."""
        if n < 2:
            return False
        if n < 4:
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True

    @staticmethod
    def factorial(n: int) -> int:
        """Факторіал n. n >= 0."""
        if n < 0:
            raise ValueError("n must be non-negative")
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

    @staticmethod
    def fibonacci(n: int) -> int:
        """n-те число Фібоначчі (F0=0, F1=1). n >= 0."""
        if n < 0:
            raise ValueError("n must be non-negative")
        if n < 2:
            return n
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b


def demo() -> None:
    print("gcd(48, 18) =", MathUtils.gcd(48, 18))
    print("is_prime(17) =", MathUtils.is_prime(17))
    print("factorial(5) =", MathUtils.factorial(5))
    print("fibonacci(10) =", MathUtils.fibonacci(10))


if __name__ == "__main__":
    demo()
