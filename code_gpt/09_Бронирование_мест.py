"""
ПРАКТИЧЕСКАЯ РАБОТА 09. БРОНИРОВАНИЕ МЕСТ В АУДИТОРИИ
Тема: согласованная операция над коллекцией объектов.

Идея:
- Seat — одно место. Оно хранит ряд, номер и имя бронирующего.
- Hall — аудитория со всеми местами.

Главное правило: сначала проверяем ВСЕ места в запросе, и только если все свободны,
делаем бронь. Поэтому не получится забронировать половину мест, а потом остановиться.
"""


class Seat:
    def __init__(self, row, number):
        self.row = row
        self.number = number
        self.reserved_by = None       # None означает, что место свободно

    def is_free(self):
        return self.reserved_by is None


class Hall:
    def __init__(self):
        # Создаём 3 ряда по 4 места
        self.seats = []
        for row in range(1, 4):
            for number in range(1, 5):
                self.seats.append(Seat(row, number))

    def find_seat(self, row, number):
        for seat in self.seats:
            if seat.row == row and seat.number == number:
                return seat
        return None

    def reserve(self, name, places):
        # Шаг 1. Находим все места и проверяем, что они существуют и свободны.
        selected = []
        for row, number in places:
            seat = self.find_seat(row, number)
            if seat is None or not seat.is_free():
                print(f"Бронь для {name} отклонена: место ({row}, {number}) недоступно.")
                return False
            selected.append(seat)

        # Шаг 2. Только после успешной проверки бронируем все места.
        for seat in selected:
            seat.reserved_by = name
        print(f"Места {places} забронированы для {name}.")
        return True

    def cancel(self, row, number):
        seat = self.find_seat(row, number)
        if seat is None or seat.is_free():
            print("Нельзя отменить: место не найдено или оно свободно.")
            return False
        print(f"Бронь места ({row}, {number}) для {seat.reserved_by} отменена.")
        seat.reserved_by = None
        return True

    def show(self):
        print("\nСостояние аудитории:")
        for seat in self.seats:
            status = "свободно" if seat.is_free() else f"занято: {seat.reserved_by}"
            print(f"Ряд {seat.row}, место {seat.number}: {status}")


# ДЕМОНСТРАЦИЯ
hall = Hall()
hall.reserve("Анна", [(1, 1), (1, 2)])
hall.reserve("Борис", [(1, 2), (1, 3)])  # Вся бронь отклоняется: (1, 2) занято
print("Место (1, 3) всё ещё свободно:", hall.find_seat(1, 3).is_free())
hall.cancel(1, 2)
hall.reserve("Борис", [(1, 2), (1, 3)])  # Теперь оба места свободны
hall.show()
