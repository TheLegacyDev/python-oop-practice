"""
ПРАКТИЧЕСКАЯ РАБОТА 14. СРАВНЕНИЕ СПОСОБОВ ДОСТАВКИ
Тема: полиморфизм — один метод, разные расчёты.

У каждого способа доставки есть calculate(weight_kg, distance_km), но формула своя:
- самовывоз: бесплатно;
- курьер: 200 руб. + 15 руб. за километр, а при массе больше 5 кг ещё 100 руб.;
- пункт выдачи: 150 руб. + 40 руб. за каждый начатый килограмм.
"""

import math


class DeliveryMethod:
    def calculate(self, weight_kg, distance_km):
        raise NotImplementedError


class Pickup(DeliveryMethod):
    def calculate(self, weight_kg, distance_km):
        return 0


class Courier(DeliveryMethod):
    def calculate(self, weight_kg, distance_km):
        cost = 200 + 15 * distance_km
        if weight_kg > 5:
            cost += 100
        return cost


class ParcelPoint(DeliveryMethod):
    def calculate(self, weight_kg, distance_km):
        started_kilograms = math.ceil(weight_kg)
        return 150 + 40 * started_kilograms


# ДЕМОНСТРАЦИЯ
methods = [
    ("Самовывоз", Pickup()),
    ("Курьер", Courier()),
    ("Пункт выдачи", ParcelPoint())
]

weight = 2.5
distance = 10
print(f"Стоимость доставки для {weight} кг и {distance} км:")
for name, method in methods:
    print(f"{name}: {method.calculate(weight, distance)} руб.")

print("\nЕсли масса увеличится до 6 кг:")
weight = 6
for name, method in methods:
    print(f"{name}: {method.calculate(weight, distance)} руб.")
