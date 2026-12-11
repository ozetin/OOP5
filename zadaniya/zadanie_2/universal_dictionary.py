"""Задание 2, вариант 8.

Реализовать простейший словарь с ключами и значениями произвольных типов.
Ключ и значение параметризовать двумя разными обобщёнными параметрами.
"""


class UniversalDictionary[KeyType, ValueType]:
    def __init__(self) -> None:
        self._data: dict[KeyType, ValueType] = {}

    def __setitem__(self, key: KeyType, value: ValueType) -> None:
        self._data[key] = value

    def __getitem__(self, key: KeyType) -> ValueType:
        return self._data[key]
