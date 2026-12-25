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
        self.items.append(item)
        


cart = ShoppingCart()

item1 = CartItem("Тетрадь", 80, 2)
item2 = CartItem("Ручка", 30, 3)

cart.add_item(item1)