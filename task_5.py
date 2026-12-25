import math
class ReadingTracker:

    def __init__(self, name, n_of_p, readp, d_plan):
        self.name = name
        self.n_of_p = n_of_p
        self.readp = readp
        self.d_plan = d_plan

    def read_pages(self, n):
        self.readp += n
        if self.readp >= self.n_of_p:
            self.readp = self.n_of_p
            print("Книга прочитана полностью")

    
    def ostatok(self):
        return self.n_of_p - self.readp
    
    def ost_in_percent(self):
        return round((self.readp/self.n_of_p)*100, 2)
    
    def days_to_finish(self):
        left = self.ostatok()
        if left <= 0:
            return 0
        else:
            return math.ceil(left/self.d_plan)
    
    def change_dplan(self, new_plan):
        self.d_plan = new_plan
        print(f"План изменен {self.d_plan}")

    def report(self):
        print(f"В книге {self.n_of_p} страниц. Прочитано {self.readp} страниц, план — {self.d_plan} страниц в день.")
        print(f"остается {self.ostatok()}, прочитано {self.ost_in_percent()}%, нужно {self.days_to_finish()} дней")

book = ReadingTracker("Книга1", 240, 75, 30)

print("Первоначальная")
book.report()

book.change_dplan(40)

print("С изменением плана читаем 40 и выводим")
book.read_pages(20)
book.report()

print("Читаем полностью")
book.read_pages(200)
book.report()