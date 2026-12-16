### Полиморфизм — один интерфейс (одинаковое имя метода), но разная реализация в классах.


class Animal:
    """Базовый класс животного"""

    def __init__(self, name: str) -> None:
        self.name = name

    def make_sound(self) -> None:
        print(f"{self.name} издаёт звук")


class Dog(Animal):
    def make_sound(self) -> None:
        print(f"{self.name}: Гав-гав!")


class Cat(Animal):
    def make_sound(self) -> None:
        print(f"{self.name}: Мяу-мяу!")


class Cow(Animal):
    def make_sound(self) -> None:
        print(f"{self.name}: Му-у-у!")


def play_sounds(animals: list[Animal]) -> None:
    """Функция не проверяет тип объекта — просто вызывает общий метод make_sound()"""
    for animal in animals:
        animal.make_sound()


zoo = [
    Dog("Рекс"),
    Cat("Мурка"),
    Cow("Бурёнка"),
]

play_sounds(zoo)
