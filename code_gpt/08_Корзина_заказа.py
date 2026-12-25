"""
ПРАКТИЧЕСКАЯ РАБОТА 08. КОРЗИНА ЗАКАЗА
Тема: композиция и делегирование расчётов.

Идея:
- CartItem — одна позиция заказа. Она сама знает, как посчитать свою стоимость.
- ShoppingCart — корзина. Она хранит позиции и складывает их стоимости.

Важно: корзина НЕ пересчитывает цену каждой позиции самостоятельно, а вызывает
метод item.total(). Это и есть делегирование расчёта.
"""


class CartItem:
    def __init__(self, name, price, quantity):
        self.name = name              # Название товара
        self.price = price            # Цена за одну штуку
        self.quantity = quantity      # Количество штук

    def total(self):
        """Возвращает стоимость всей этой позиции."""
        return self.price * self.quantity


class ShoppingCart:
    def __init__(self):
        self.items = []               # Здесь будут храниться объекты CartItem

    def add_item(self, item):
        self.items.append(item)

    def remove_item(self, index):
        """Удаляет позицию по индексу (нумерация начинается с нуля)."""
        if 0 <= index < len(self.items):
            self.items.pop(index)
        else:
            print("Такой позиции в корзине нет.")

    def total(self):
        """Складывает стоимость всех позиций."""
        result = 0
        for item in self.items:
            result += item.total()    # Просим каждую позицию посчитать себя
        return result

    def show(self):
        print("Состав корзины:")
        for item in self.items:
            print(f"{item.name}: {item.quantity} шт. × {item.price} руб. = {item.total()} руб.")
        print(f"Итого: {self.total()} руб.")


# ДЕМОНСТРАЦИЯ
cart = ShoppingCart()
notebooks = CartItem("Тетрадь", 80, 2)
pens = CartItem("Ручка", 30, 3)

cart.add_item(notebooks)
cart.add_item(pens)
print("1. Исходная корзина:")
cart.show()                         # 160 + 90 = 250

notebooks.quantity = 3              # Меняем количество прямо у объекта позиции
print("\n2. После изменения количества тетрадей:")
cart.show()                         # 240 + 90 = 330

cart.remove_item(1)                 # Удаляем ручки (индекс 1)
print("\n3. После удаления ручек:")
cart.show()                         # Осталось 240 руб.
