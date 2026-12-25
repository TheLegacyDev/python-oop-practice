class StockItem:
    def __init__(self, name, price, ostatok, min_zap):
        self.name = name
        self.price = price
        self.ostatok = ostatok
        self.min_zap = min_zap

    def receive(self, n):
        self.ostatok += n
    
    def issue(self, n):
        if n > self.ostatok:
            print(f"Нельзя выдать {n} - на складе всего {self.ostatok} шт.")
        else:
            self.ostatok -= n

    def change_price(self, new_price):
        self.price = new_price
    
    def summary(self):
        total_cost = self.price * self.ostatok

        text = f"Товар: {self.name}\n"
        text += f"Осталось: {self.ostatok}\n"
        text += f"Общая стоимость: {total_cost} руб.\n"

        if self.ostatok < self.min_zap:
            text += "❗Пора пополнять запас.\n"
        
        return text
    

# ---демонстрация---
item = StockItem("Карандаш", 125, 10, 10)

item.receive(2)
item.issue(3)

#item.change_price(130)

#item.issue(20)

print(item.summary())