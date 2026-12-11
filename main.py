from zadaniya.zadanie_1 import Person
from zadaniya.zadanie_2 import UniversalDictionary


def zadanie_1() -> None:
    print("Задание 1")

    person = Person()
    person.set_age(20)


def zadanie_2() -> None:
    print("\nЗадание 2")

    numbers: UniversalDictionary[str, int] = UniversalDictionary()
    numbers["один"] = 1
    numbers["два"] = 2

    people: UniversalDictionary[int, str] = UniversalDictionary()
    people[1] = "Анна"
    people[2] = "Иван"

    print(f'Ключ "один", значение: {numbers["один"]}')
    print(f"Ключ 2, значение: {people[2]}")


if __name__ == "__main__":
    zadanie_1()
    zadanie_2()
