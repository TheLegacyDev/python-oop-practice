"""
ПРАКТИЧЕСКАЯ РАБОТА 17. ПРОДАЖА БИЛЕТОВ РАЗНЫХ КАТЕГОРИЙ
Тема: композиция с полиморфными объектами.

Ticket — общий тип билета. Его подклассы по-разному отвечают на два вопроса:
- places() — сколько посетителей занимает билет;
- price() — сколько билет стоит.

Event хранит разные билеты и просто вызывает у каждого эти два метода.
"""


class Ticket:
    def __init__(self, base_price):
        self.base_price = base_price

    def places(self):
        raise NotImplementedError

    def price(self):
        raise NotImplementedError


class RegularTicket(Ticket):
    def places(self):
        return 1

    def price(self):
        return self.base_price


class StudentTicket(Ticket):
    def places(self):
        return 1

    def price(self):
        return self.base_price * 0.5


class GroupTicket(Ticket):
    def __init__(self, base_price, people_count):
        super().__init__(base_price)
        self.people_count = people_count

    def places(self):
        return self.people_count

    def price(self):
        return self.base_price * self.people_count * 0.9


class Event:
    def __init__(self):
        self.tickets = []

    def add_ticket(self, ticket):
        self.tickets.append(ticket)

    def summary(self):
        visitors = sum(ticket.places() for ticket in self.tickets)
        revenue = sum(ticket.price() for ticket in self.tickets)
        print(f"Посетителей: {visitors}")
        print(f"Выручка: {revenue:.2f} руб.")


# ДЕМОНСТРАЦИЯ
base_price = 600
event = Event()
event.add_ticket(RegularTicket(base_price))
event.add_ticket(StudentTicket(base_price))
event.add_ticket(GroupTicket(base_price, 3))

event.summary()                     # 5 посетителей и 2520 руб.
