#9. Бронирование мест в аудитории
class Seat:
    def __init__(self, row, number):
        self.row = row
        self.number = number
        self.reserved_by = None

class Hall:
    def __init__(self):
        self.places = []

        for row in range (3):
            row_places = []

            for number in range (4):
                row_places.append(Seat(row + 1, number + 1))
        
            self.places.append(row_places)
            # Создали пустой зал и добавили
            
    def cancel (self, places):
        for row, number in places:
            seat = self.places[row - 1][number - 1]
            seat.reserved_by = None
            print(f"Бронь отменена, место - {row}, {number}")

    def reserve(self, name, places):
        for row, number in places:
            seat = self.places[row - 1][number - 1]

            if seat.reserved_by != None:
                print(f"{name}, нет возможности, место занято на имя - {seat.reserved_by}, бронь обнулена")
                return
            
        for row, number in places:
            seat = self.places[row - 1][number - 1]
            print(f"Место свободно, забронировано на имя: {name}")
            seat.reserved_by = name

    def result(self):
        for row in self.places:
            for seat in row:
                if seat.reserved_by == None:
                    print(f"-Место свободно {seat.row}, {seat.number}")
                else:
                    print(f"-Место занято {seat.row}, {seat.number} - {seat.reserved_by}")
hall = Hall()
# Создали пустой зал

hall.reserve("Анна", [(1, 1), (1, 2)])
hall.reserve("Борис", [(1, 2), (1, 3)])

hall.result()

hall.cancel([(1,2)])

hall.reserve("Борис", [(1, 2), (1, 3)])
hall.result()