"""
ПРАКТИЧЕСКАЯ РАБОТА 15. РАСЧЁТ ВОЗНАГРАЖДЕНИЯ ИСПОЛНИТЕЛЯМ
Тема: общая часть базового класса и поведение подклассов.

Employee хранит общие данные — имя. Три дочерних класса считают оплату по-разному:
- FixedEmployee — фиксированная сумма;
- HourlyEmployee — ставка за час × количество часов;
- PieceEmployee — ставка за изделие × количество изделий.
"""


class Employee:
    def __init__(self, name):
        self.name = name

    def calculate_pay(self):
        raise NotImplementedError("Подкласс должен определить расчёт оплаты")


class FixedEmployee(Employee):
    def __init__(self, name, amount):
        super().__init__(name)
        self.amount = amount

    def calculate_pay(self):
        return self.amount


class HourlyEmployee(Employee):
    def __init__(self, name, rate, hours):
        super().__init__(name)
        self.rate = rate
        self.hours = hours

    def calculate_pay(self):
        return self.rate * self.hours


class PieceEmployee(Employee):
    def __init__(self, name, rate_per_item, items_count):
        super().__init__(name)
        self.rate_per_item = rate_per_item
        self.items_count = items_count

    def calculate_pay(self):
        return self.rate_per_item * self.items_count


# ДЕМОНСТРАЦИЯ
employees = [
    FixedEmployee("Анна", 5000),
    HourlyEmployee("Борис", 400, 12),
    PieceEmployee("Вера", 100, 30)
]

for employee in employees:
    print(f"{employee.name}: {employee.calculate_pay()} руб.")

print("Общая сумма:", sum(employee.calculate_pay() for employee in employees), "руб.")

# Меняем количество часов Бориса и повторяем расчёт.
employees[1].hours = 15
print("\nПосле изменения часов Бориса:")
for employee in employees:
    print(f"{employee.name}: {employee.calculate_pay()} руб.")
print("Новая общая сумма:", sum(employee.calculate_pay() for employee in employees), "руб.")
