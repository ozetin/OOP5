from collections.abc import Callable
from typing import cast, get_type_hints

import pytest

from zadaniya.zadanie_1 import Person


def test_method_annotations() -> None:
    hints = get_type_hints(Person.set_age)
    assert hints["age"] is int
    assert hints["return"] is type(None)


def test_correct_age_type(capsys: pytest.CaptureFixture[str]) -> None:
    person = Person()
    person.set_age(20)

    assert person.age == 20
    assert capsys.readouterr().out == "Тип верен\n"


def test_incorrect_age_type(capsys: pytest.CaptureFixture[str]) -> None:
    person = Person()
    set_age = cast(Callable[[object], None], person.set_age)
    set_age("20")

    assert not hasattr(person, "age")
    assert capsys.readouterr().out == "Неверный тип аргумента age\n"


def test_incorrect_value_does_not_replace_age(
    capsys: pytest.CaptureFixture[str],
) -> None:
    person = Person()
    person.set_age(20)

    set_age = cast(Callable[[object], None], person.set_age)
    set_age(20.5)

    assert person.age == 20
    assert capsys.readouterr().out.endswith("Неверный тип аргумента age\n")
