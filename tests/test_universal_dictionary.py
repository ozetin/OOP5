import pytest

from zadaniya.zadanie_2 import UniversalDictionary


def test_string_keys_and_integer_values() -> None:
    dictionary: UniversalDictionary[str, int] = UniversalDictionary()
    dictionary["one"] = 1
    assert dictionary["one"] == 1


def test_integer_keys_and_string_values() -> None:
    dictionary: UniversalDictionary[int, str] = UniversalDictionary()
    dictionary[1] = "one"
    assert dictionary[1] == "one"


def test_different_complex_types() -> None:
    dictionary: UniversalDictionary[tuple[int, int], list[str]] = UniversalDictionary()
    dictionary[(1, 2)] = ["one", "two"]
    assert dictionary[(1, 2)] == ["one", "two"]


def test_value_replacement() -> None:
    dictionary: UniversalDictionary[str, int] = UniversalDictionary()
    dictionary["value"] = 1
    dictionary["value"] = 2
    assert dictionary["value"] == 2


def test_missing_key() -> None:
    dictionary: UniversalDictionary[str, int] = UniversalDictionary()
    with pytest.raises(KeyError):
        dictionary["missing"]
