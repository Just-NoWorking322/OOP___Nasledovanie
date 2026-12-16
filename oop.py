### ОСНОВЫЫ ООП - Наследование и Полиморфизм !

### ООП - объектное ориентированное программирование !
### class - ЧЕРТЕЖ

## Наследование
class Device:
    """ОБЬЕКТ(родительный класс) электронного устройства"""
    def __init__(self, brand: str, model: str, price: float):
        self.brand = brand # бренд
        self.model = model # модель 
        self.price = price # цена
        self.is_powered = False #

    def power(self) -> None:
        self.is_powered = not self.is_powered
        state = "Включено" if self.is_powered else "Выключено"
        print(f"Устройство {self.brand} {self.model} теперь {state}")

    def g_info(self) -> str:
        return f"{self.brand} {self.model} (Цена: {self.price:.3f} сом)"

class SmartPhone(Device):
    def __init__(self, brand, model, price, size, sim_cart):
        super().__init__(brand, model, price)

        self.size = size
        self.sim_cart = sim_cart
        self.battery = 100

    def g_info(self) -> str:
        base_info = super().g_info()
        return f"Смартфон: {base_info}, Размер Экрана {self.size}, Sim-карта {self.sim_cart}"

    def called(self, phone_number: str) -> None:
        if not self.is_powered:
            print("Сначала поставьте телефон на зарядку")
            return
        print(f"Звонок на номер {phone_number} со смартфона {self.brand}")

class Laptop(Device):
    def __init__(self, brand, model, price, ram, vram, cpu):
        super().__init__(brand, model, price)

        self.ram = ram
        self.vram = vram
        self.cpu = cpu

    def g_info(self):
        return f""" 
                    <<| Ноутбук:  {super().g_info()} |>>
                    <<| Процессор         {self.cpu} |>>
                    <<| Видео Память     {self.vram} |>>
                    <<| Оперативная память{self.ram} |>>
                """
    def compile(self, project_name: str) -> None:
            if not self.is_powered:
                print(f"Ноутбук {self.brand} выключен")
                return
            print(f"Компиляция проекта <{project_name}> на процессоре {self.cpu}...")
            # print("25%")
            # print("50%")
            # print("75%")
            # print("99%")
            for procent in (10, 20, 30, 37 , 44, 53, 67, 72, 80, 86, 90, 91, 94, 97, 99, 100):
                print(f"{procent}%")
            print("Работа окончена успешно")

phone = SmartPhone("Apple", "Iphone 19 Ultra Pro Max", 400000.444, size=7.4, sim_cart=3)
laptop = Laptop("ASUS", "ROG Strix SCAR 18 (2026) G835LXG ", 650000.4545, 128, 24, "Intel Core Ultra 9 290HX Plus" )

print(phone.g_info())
print(laptop.g_info())

phone.power()
phone.called("+9996504077700")

laptop.power()
laptop.compile("Geeks Project on Backend with new Apperience")

### Полиморфизм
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


print("\n--- Полиморфизм: животные ---")
zoo = [
    Dog("Рекс"),
    Cat("Мурка"),
    Cow("Бурёнка"),
]
play_sounds(zoo)

# И то же самое уже было выше с Device: у phone и laptop разные классы,
# но один общий метод g_info()!
print("\n--- Полиморфизм на примере наших устройств ---")
for device in (phone, laptop):
    print(device.g_info())



### Полиморфизм 
