## Классы в Python 

class Cat: ## GreenCat - CamelCase - Верблюжий регистр - 
    ## - каждое новое слово пишется слитно и с большой буквы

    def __init__(self, name, color): ### __init__ метод - который говорит про обьект
        self.name = name ## self.name это личное имя кота
        self.color = color ## self обозначает конкретно этого кота 
        self.is_hungry = True ## Каждый созданный котик рождается голодным 

    def say_meow(self): # Метод это десйствие которое может совершить наш класс
        print(f"{self.name} умеет говорить Мяуу")

    def feed(self, food):
        if self.is_hungry:
            self.is_hungry = False
            print(f"{self.name} с аппетитом насытился едой {food} теперь он сытый")
        else:
            print(f"{self.name} уже сытый, он не голоден")

    def sleep(self):
        print(f"{self.name} свернулся клубочком и спит")

cat1 = Cat(color="Рыжий", name="Барсик") ## 1-й обьект класса
cat2 = Cat(name="Мурка", color="Белый") ## 2-й обьект класса
cat3 = Cat(name="Уголек", color="Черный") ## ## 3-й обьект класса

print(f"Кота 1: зовут {cat1.name}, цвет {cat1.color}") # ВЫЗОВ ОБЬЕКТА КЛАССА - Созданный обьект по чертежу
print(f"Кота 2: зовут {cat2.name}, цвет {cat2.color}")
print(f"Кота 3: зовут {cat3.name}, цвет {cat3.color}")

cat1.say_meow()
cat2.say_meow()
cat3.say_meow()

cat1.feed("Рыбкуу")
cat2.feed("Молоко")
cat1.feed("Корм")
cat3.feed("Колбаса")

cat3.sleep()


class PiggyBank:
    """Копилка для денег"""

    def __init__(self, owner: str):
        """owner - владелец копилки
           coins - деньги
        """

        self.owner = owner 
        self.coins = 0 ## при создании копилки денег там 0

    def add_money(self, amount: int):
        """Положить деньги в копилку"""
        if amount > 0:
            self.coins += amount
            print(f" В копилку {self.owner} добавлено {amount} монет. Всего {self.coins} монет")
        else:
            print("В копилку можно добавить только положительную сумму монет")

    def break_piggy(self):
        saved = self.coins
        self.coins = 0
        print(f"Вы разбили копилку {self.owner}, Получено {saved} монет")
        return saved
        
def break_piggy(self):
        saved = self.coins
        self.coins = 0
        print(f"Вы разбили копилку {self.owner}, Получено {saved} монет")
        return saved
money1 = PiggyBank("Азамат")

money1.add_money(100)
money1.add_money(200)
money1.add_money(300)
money1.add_money(400)
money1.add_money(500)

cash = money1.break_piggy()
print(f"У нас на руках теперь {cash} монет")
print(f"Остаток монет в копилке составляет {money1.coins} монет")


# Вопрос 1: Зачем писать `self` первым аргументом?
# Вопрос 2: Зачем два подчеркивания в `__init__`?
# Вопрос 3: Чем отличается функция от метода?







# Минусы процедурного подхода:
# - Нет жесткой структуры: можно случайно написать "grade" вместо "grades", и программа упадет.
# - Данные лежат отдельно от функций, которые их обрабатывают.
# - Сложно масштабировать и поддерживать чистоту кода.