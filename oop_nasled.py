# множественное наследование! 

### Создание Родительных элементов Телефона

class Phone:
    def call(self, number):
        print("Звоним на номер телефона", number)

class Camera:
    def photo(self):
        print("вы сделали фото!!")

class MusicPlayer:
    def play(self, song):
        print("Играет трек: ", song)

class SmartPhone(Phone, Camera, MusicPlayer):
    ## класс наследник с несколькими родительными классами
    def __init__(self, model):
        self.model = model

    def show_info_in_phone(self):
        print(f"Бестселлер среди телефонов с моделью {self.model}")

phone = SmartPhone("Iphone 16 Ultra Mega Poco Pro Max")
phone.show_info_in_phone()
phone.call("+996 555 444 333")
phone.photo()
phone.play("Bethoven - Queen")


class Human:
    def live(self):
        print("Привет я Человек")

class Mom(Human):
    def live(self):
        print("Привет я Мама")

class Daddy(Human):
    def live(self):
        print("Привет я Папа")

class Child(Mom, Daddy):
    pass

kid = Child()
print("Вопрос кого выберет ребенок при вызове <<<    kid.live()   >>> ?")

kid.live()

## MRO (Method Resolution Order) - Порядок по которому Python ищет методы 
## И атрибуты внутри классов(чертежах)

# Цикл показывающий точный путь по которому Python ищет методы !
for i, step in enumerate(Child.mro(), 1):
    print(f" ШАГ{i}, {step.__name__}")

### MIXIN - примеси - mix  - in внутри 

class LoggerMixin:
    def log(self, message):
        print(f"LOG : {self.__class__.__name__} {message}")

class DiscountMixin:
    def get_discount_price(self, persent):
        discount_amount = self.price * (persent / 100)
        return self.price - discount_amount

class Product:
    def __init__(self, title, price):
        self.title = title
        self.price = price

class Laptop(Product, LoggerMixin, DiscountMixin):
    def buy(self):
        self.log(f"Товар '{self.title}' успешно продан за '{self.price}'")

laptop = Laptop("Mac mini", 160000)
laptop.log("Ноутбек распакован")

price_with_sale = laptop.get_discount_price(10)
print(f"Цена товвара с учетом скидки: {price_with_sale} сом")

laptop.buy()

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
