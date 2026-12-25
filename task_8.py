class CartItem:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total(self):
        result = self.quantity * self.price
        return result

class ShoppingCart: 
    def __init__(self):
        self.items = []

    def add_item(self,item):
        print(f"Добавлен товар - {item.name}")
        self.items.append(item)

    def del_item(self, index):
        item = self.items[index]
        print(f"Товар удалён - {item.name}")
        self.items.pop(index)

    def total_price(self):
        result = 0
        for item in self.items:
            result += item.total()
        return result
    
    def show(self):
        for item in self.items:
            print()
            print(f"Количество: {item.quantity}")
            print(f"Товар: {item.name}")
            print(f"На сумму: {item.total()}")
            print()
        print(f"Общая сумма - {self.total_price()}")

cart = ShoppingCart()

item1 = CartItem("Тетрадь", 80, 2)
item2 = CartItem("Ручка", 30, 3)

cart.add_item(item1)
cart.add_item(item2)

item1.quantity = 3
cart.show()

cart.del_item(1)
cart.show()