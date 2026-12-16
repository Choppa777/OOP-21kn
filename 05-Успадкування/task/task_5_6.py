"""Задача 5.6 — Person, Student, find_students, Teacher."""


class Person:
    """Person with a surname and an age."""

    def __init__(self, surname: str, age: int):
        self.surname = surname
        self.age = age

    def info(self) -> str:
        return f"{self.surname}, {self.age}"


class Student(Person):
    """Person that studies in a group."""

    def __init__(self, surname: str, age: int, group: str):
        super().__init__(surname, age)
        self.group = group

    def info(self) -> str:
        return f"{super().info()}, group {self.group}"


def find_students(people: list[Person]) -> list[Student]:
    return [person for person in people if isinstance(person, Student)]


class Teacher(Person):
    """Person that works at a department."""

    def __init__(self, surname: str, age: int, department: str):
        super().__init__(surname, age)
        self.department = department

    def info(self) -> str:
        return f"{super().info()}, department {self.department}"


def demo() -> None:
    # student info
    print("Student('Koval', 19, 'A1').info()", "->", Student('Koval', 19, 'A1').info())

    # teacher is person
    print("isinstance(Teacher('Bondar', 40, 'Math'), Person)", "->", isinstance(Teacher('Bondar', 40, 'Math'), Person))

    # find students
    student = Student('Koval', 19, 'A1')
    people = [student, Teacher('Bondar', 40, 'Math'), Person('Ivanov', 30)]
    print('find_students(people)', "->", find_students(people))


# --- тести ---

def test_student_info():
    assert Student("Koval", 19, "A1").info() == "Koval, 19, group A1"


def test_teacher_is_person():
    assert isinstance(Teacher("Bondar", 40, "Math"), Person)


def test_find_students():
    student = Student("Koval", 19, "A1")
    people = [student, Teacher("Bondar", 40, "Math"), Person("Ivanov", 30)]

    assert find_students(people) == [student]


if __name__ == "__main__":
    demo()
