"""Задание 1, вариант 8.

Создать класс Person с методом set_age(age: int) -> None. С помощью
get_type_hints проверить тип аргумента age при установке значения.
"""

from typing import get_type_hints


class Person:
    age: int

    def set_age(self, age: int) -> None:
        hints = get_type_hints(Person.set_age)
        expected_type = hints["age"]

        if isinstance(age, expected_type):
            self.age = age
            print("Тип верен")
        else:
            print("Неверный тип аргумента age")
