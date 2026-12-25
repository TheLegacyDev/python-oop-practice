"""
ПРАКТИЧЕСКАЯ РАБОТА 13. РАСЧЁТ ПАРАМЕТРОВ ГЕОМЕТРИЧЕСКИХ ФИГУР
Тема: наследование и переопределение методов.

Идея:
- Shape — общий родительский класс фигуры.
- Rectangle, Circle и RightTriangle наследуются от Shape.
- У всех есть area() и perimeter(), но формулы разные.

Это полиморфизм: в цикле вызываем одинаковые методы, а Python выполняет нужную
версию метода в зависимости от типа конкретного объекта.
"""

import math


class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        raise NotImplementedError("У каждой фигуры должна быть своя формула площади")

    def perimeter(self):
        raise NotImplementedError("У каждой фигуры должна быть своя формула периметра")


class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Прямоугольник")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Круг")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class RightTriangle(Shape):
    def __init__(self, a, b):
        super().__init__("Прямоугольный треугольник")
        self.a = a
        self.b = b
        self.hypotenuse = math.sqrt(a ** 2 + b ** 2)

    def area(self):
        return self.a * self.b / 2

    def perimeter(self):
        return self.a + self.b + self.hypotenuse


# ДЕМОНСТРАЦИЯ
shapes = [
    Rectangle(3, 4),
    RightTriangle(3, 4),
    Circle(2)
]

total_area = 0
for shape in shapes:
    print(f"{shape.name}: площадь = {shape.area():.2f}, периметр = {shape.perimeter():.2f}")
    total_area += shape.area()

print(f"Сумма площадей: {total_area:.2f}")
