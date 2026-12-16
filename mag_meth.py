class Money:
    def __init__(self, amount): ## инитиализация зависимостей - конкретный созданный обьект
        self.amount = amount

    def __str__(self): ### выводит нам вывод который перебивает <__main__.Money object at 0x...>
        return f"Моnеу {self.amount} сом"

    def __repr__(self): ### тот же str только внутри списков ([m1, m2]) 
        return f"Моnеу {self.amount}"

    ### методы сравнения == > < 

    def __eq__(self, other): ## equal = равно
        if not isinstance(other, Money):
            return False
        return self.amount == other.amount

    def __lt__(self, other): ## lt = less then - меньше < срабатывает при m1 < m2 
        return self.amount < other.amount

    def __gt__(self, other): ## gt = greater then - больше > срабатывает при m1 > m2 
        return self.amount > other.amount

    def __add__(self, other): ### add - Добавление/сложение 
        if isinstance(other, Money):
            return Money(self.amount + other.amount)
        return Money(self.amount + other)
    
    def __sub__(self, other): ## sub - substract вычитание
            if isinstance(other, Money):
                return Money(self.amount - other.amount)
            return Money(self.amount - other)

    def __mul__(self, number):
        return Money(self.amount * number)

    # def __truediv__(self, number):
    #     return Money(self.amount / number)
    
    @staticmethod ### нету self 
    def to_usd(som, rate=88):
        return round(som / rate, 2)


m1 = Money(1000)
print(m1)
m2 = Money(2000)
print(m2)

print([m1, m2])

print(f"{m1} < {m2} (__lt__):", m1 < m2)                     # m1.__lt__(m2)
print(f"{m2} > {m1} (__gt__):", m2 > m1)                     # m2.__gt__(m1)
print(f"{m1} == Money(1000) (__eq__):", m1 == Money(1000))   # m1.__eq__(...)

print(f"Сложение (__add__): {m1} + {m2} = {m1 + m2}")         # m1.__add__(m2)
print(f"Прибавить число (__add__): {m1} + 500 = {m1 + 500}") # m1.__add__(500)
print(f"Вычитание (__sub__): {m2} - {m1} = {m2 - m1}")       # m2.__sub__(m1)
print(f"Умножение (__mul__): {m1} * 3 = {m1 * 3}")           # m1.__mul__(3)

print("Сомы в доллары", Money.to_usd(4450), "USD")
