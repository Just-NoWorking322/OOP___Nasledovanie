#### ИНКАПСУЛЯИЦИЯ И АБСТРАКЦИЯ 

price = 2000 ## изначальная цена 
print(price)

price = 2500 ## ценап которую мы перезаписали 
print(price)

# class OpenCart:
#     """Наша карта для пользования финансами"""
#     def __init__(self, owner: str, balance: int):
#         self.owner = owner
#         self.balance = balance

# our_money = OpenCart("Алишер", 10000)
# print("Изначальная сумма баланса на карте: ", our_money.balance)

# our_money.balance = -99999
# print("Карта после того как ввели изменения: ",our_money.balance)

class SafetyCart:
    """Как обезопасить свои деньги ---> """
    def __init__(self, owner: str, balance: int):
            self.owner = owner
            self._balance = balance ##### protected 

    @property ### декоратор
    def balance(self) -> int:
         return self._balance

    @balance.setter
    def balance(self, value: int) -> None:
        if value < 0:
            print("Нельзя прописывать отрицательный баланс он Запрещен!!")
            return
        self._balance = value

our_money = SafetyCart("Алишер", 10000)
print("Изначальная сумма баланса на карте: ", our_money._balance)

our_money.balance = -99999
print("Карта после того как ввели изменения: ",our_money._balance)


class BonusCart(SafetyCart):
     """Наследник от SafetyCart будет брать все данные и методы через super
     а также добавлять бонус к сумме"""

     def __init__(self, owner: str, balance: int = 10000, bonus: int = 500): ### базовые настройки
          super().__init__(owner, balance)
          self.bonus = bonus

     def add_bonus(self) -> None:
          self._balance += self.bonus
          print(f"[{self.owner}] Бонус +{self.bonus}! Баланс: {self._balance}$")

card = BonusCart(owner="АЗАМ")
card.balance = -500
card.add_bonus()

# Создайте класс `Phone`:
# 1. В `__init__(self, brand: str)` задайте:
#    - `self.brand = brand` (публичный атрибут)
#    - `self._battery = 100` (защищённый атрибут)
# 2. Сделайте `@property` и `@battery.setter` для `battery`:
#    - Заряд НЕ может быть меньше 0 и больше 100 (при попытке поставить < 0 или > 100
#      выведите сообщение об ошибке и не меняйте значение).
# 3. Добавьте метод `use(self, percent: int)`:
#    - Уменьшает заряд (но не ниже 0). Если стало 0 — пишет "Телефон выключился!".
# 4. Добавьте метод `charge(self, percent: int)`:
#    - Заряжает телефон (максимум до 100%).

# Проверка:
#     p = Phone("iPhone")
#     p.battery = 500      # Ошибка! Заряд должен остаться 100
#     p.use(40)            # Осталось 60%
#     p.charge(30)         # Стало 90%

#### Абстракция 


from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount: float):
        """Каждый класс-наследник обязан реализовать этот метод"""
        pass

class MBank(Payment):
    def pay(self, amount):
        print(f"[MBank] Оплата {amount} сом через банк")

class OptimaBank(Payment):
    def pay(self, amount):
        print(f"[OptimaBank] Оплата {amount} сом через банк")

class ABank(Payment):
    def pay(self, amount):
        print(f"[ABank] Оплата {amount} сом через банк")

class EldikBank(Payment):
    def pay(self, amount):
        print(f"[EldikBank] Оплата {amount} сом через банк")

pay_1 = MBank()
pay_2 = OptimaBank()
pay_3 = ABank()
pay_4 = EldikBank()

pay_1.pay(30000)
pay_2.pay(10000)
pay_3.pay(17878)
pay_4.pay(25300)


class Hero:
    def __init__(self, name, hp):
        self.name = name
        self._hp = hp          ## _ защищенное - protected: можно использовать в наследованиях
        self.__secret = "1234" ## __ private - скрыто от всех вмешательств (Наследование)

    @property ### декоратор
    def hp(self) -> int:
            return self._hp
    
    @hp.setter
    def hp(self, value: int) -> None:
        if value > 100 or value < 0:
            print(f"[Анти-Чит] {self.name}: злоумшыленное изменение здоровья {value} заблокирован!")
            return
        self._hp = value

class Warrior(Hero):
     def __init__(self, name, hp, armor):
          super().__init__(name, hp)
          self.armor = armor
          self.__secret = "Warrior-777" ## Не сотрет секрет родителя!

     def take_hit(self, damage):
          real_damage = max(0, damage - self.armor)
          self._hp = max(0, self._hp - real_damage)
          print(f" {self.name} получил урон {real_damage} урона (броня {self.armor}) Hp = {self._hp}")

w = Warrior("Артур", hp = 100, armor=10)
w.take_hit(55)
print("HP = ", w.hp)
w.hp = 999
print("HP после попытки чита:", w.hp)
    