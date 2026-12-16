from datetime import datetime
import json
import random
import sys
import time
import urllib.request

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8") ### для того чтобы поставить Encoding utf 8


# 1. БАЗОВЫЕ КЛАССЫ (Множественное наследование)
class TimeEngine:
    def now(self) -> str:
        return datetime.now().strftime("%H:%M:%S")


class EventEngine:
    EVENTS = [
        "☕ Пора пить чай!",
        "⚡ Нагрузка на сервер выросла",
        "🎉 Кто-то сдал домашку на 10 баллов",
        "🔥 Скоро дедлайн!",
    ]

    def get_random_event(self) -> str:
        # Иногда тянем живые данные с сайта, иногда берем из списка
        if random.choice([True, False]):
            try:
                url = "https://open.er-api.com/v6/latest/USD"
                data = json.loads(urllib.request.urlopen(url, timeout=3).read())
                kgs = data["rates"]["KGS"]
                return f"💵 Курс с сайта: 1$ = {kgs:.2f} сом"
            except Exception:
                pass
        return random.choice(self.EVENTS)


# 2. РОМБ И MRO (кто первый в скобках — того метод и сработает)
class BaseNotifier:
    def notify(self, text: str) -> str:
        return text


class AlarmNotifier(BaseNotifier):
    def notify(self, text: str) -> str:
        return f"🚨 [ТРЕВОГА] {text}"


class ChillNotifier(BaseNotifier):
    def notify(self, text: str) -> str:
        return f"🌿 [СПОКОЙНО] {text}"


# 3. МИКСИНЫ (подмешиваем умения: лог в консоль и запись в файл)
class ConsoleMixin:
    def log(self, message: str) -> str:
        line = f"[{self.now()}] ({self.__class__.__name__}) {message}"
        print(line)
        return line


class FileMixin:
    def save_log(self, line: str) -> None:
        with open("clock.log", "a", encoding="utf-8") as file:
            file.write(line + "\n")


# 4. ИТОГОВЫЙ КЛАСС + @classmethod
# Поменяй местами (AlarmNotifier, ChillNotifier) -> изменится тон событий по MRO!
class SmartClock(ConsoleMixin, FileMixin, TimeEngine, EventEngine, AlarmNotifier, ChillNotifier):
    total_clocks = 0

    def __init__(self, name: str, seconds: int = 12):
        self.name = name
        self.seconds = seconds
        SmartClock.total_clocks += 1

    @classmethod
    def from_string(cls, text: str):
        # Пример строки: "Бишкек-Сервер, 12"
        name, sec = [x.strip() for x in text.split(",")]
        return cls(name, int(sec))

    @classmethod
    def show_count(cls) -> None:
        print(f"Всего создано часов: {cls.total_clocks}")

    def write_all(self, message: str) -> None:
        line = self.log(message)
        self.save_log(line)

    def run(self) -> None:
        self.write_all(f"Часы «{self.name}» запущены на {self.seconds} сек.")
        next_event = random.randint(3, 5)  # Когда случится первое событие

        for sec in range(1, self.seconds + 1):
            time.sleep(1)

            if sec == next_event:
                event = self.get_random_event()
                self.write_all(self.notify(event))  # Сработает MRO!
                next_event += random.randint(3, 5)  # Следующий случайный период
            else:
                self.write_all(f"⏱️ Тик #{sec}")

        self.write_all("Готово! Логи записаны в clock.log")


# === ЗАПУСК ===
print("MRO:", [c.__name__ for c in SmartClock.mro()])

clock = SmartClock.from_string("Geeks 45-1B, 12")
SmartClock.show_count()
clock.run()
