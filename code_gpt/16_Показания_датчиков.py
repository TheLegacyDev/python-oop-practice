"""
ПРАКТИЧЕСКАЯ РАБОТА 16. ОБРАБОТКА ПОКАЗАНИЙ ДАТЧИКОВ
Тема: абстрактный базовый класс.

Sensor — общий шаблон датчика. Нельзя создать обычный Sensor: сначала нужно выбрать
конкретный тип. Каждый дочерний класс реализует normalize(value):
- температура: оставляем число без изменений;
- влажность: оставляем число без изменений;
- напряжение: переводим милливольты в вольты.
"""

from abc import ABC, abstractmethod


class Sensor(ABC):
    def __init__(self, name, unit):
        self.name = name
        self.unit = unit
        self.last_value = None

    @abstractmethod
    def normalize(self, value):
        """Каждый вид датчика обязан определить преобразование значения."""
        pass

    def add_reading(self, value):
        self.last_value = self.normalize(value)


class TemperatureSensor(Sensor):
    def __init__(self):
        super().__init__("Температура", "°C")

    def normalize(self, value):
        return value


class HumiditySensor(Sensor):
    def __init__(self):
        super().__init__("Влажность", "%")

    def normalize(self, value):
        return value


class VoltageSensor(Sensor):
    def __init__(self):
        super().__init__("Напряжение", "В")

    def normalize(self, value):
        return value / 1000          # Например, 3300 мВ -> 3.3 В


# ДЕМОНСТРАЦИЯ
sensors = [TemperatureSensor(), HumiditySensor(), VoltageSensor()]
readings = [23, 45, 3300]

for sensor, value in zip(sensors, readings):
    sensor.add_reading(value)

for sensor in sensors:
    print(f"{sensor.name}: {sensor.last_value} {sensor.unit}")

# Sensor нельзя создать напрямую, потому что normalize() — абстрактный метод.
# Вместо него используем конкретные классы датчиков.
