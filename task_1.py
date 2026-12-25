class StudentCard:

    def __init__(self, name, group):
        self.name = name
        self.group = group
        self.osenka = []

    def add_osenka(self, osenka):
        if 2 <= osenka <= 5:
            self.osenka.append(osenka)
        else:
            print("Оценка должна быть от 2 до 5")

    def average(self):
        if not self.osenka:
            return None
        return sum(self.osenka) / len(self.osenka)
    
    def summary(self):
        res = self.average()
        if res is None:
            return f"Студент: {self.name}, группа: {self.group}. Оценок нет."
        else:
            return f"Студент: {self.name}, средний балл: {res:.2f}"
        
card1 = StudentCard("Никита", "ИД-201кис")
card2 = StudentCard("Шлёпа", "ЭБУ-111")

card1.add_osenka(5)
card1.add_osenka(3)
card1.add_osenka(4)

card1.osenka[1] = 2

print(card1.summary())
print(card2.summary())