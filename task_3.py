class TripLog: 

    def __init__(self, owner):
        self.owner = owner
        # Создал пустой список для будущих поездок
        self.trips = []

    def add_trip(self, name, distance, minutes):
        self.trips.append({
            "name": name,
            "distance": distance,
            "time": minutes
        }) # Эта команда берет то, что в скобках, и кладет в список 
        print (f"Добавлена поездка {name}.")
    def remove_trip(self, index): # Индекс - порядковый номер 
        
        if 0 <= index < len(self.trips): # "len" считает сколько вообще поездок в журнале
            removed = self.trips.pop(index) # Как я узнал, "del" удаляет из списка, когда же "pop" вытаскивает и удаляет элемент под этим номером, что например поможет мне для вывода пользователю строки об удалении
            print (f"Удалена поездка: {removed['name']}.")
        else:
            print ("Error: Этой поездки с таким индексом не существует.")
    
    def get_summary(self):
        
        if not self.trips:
            return "Поездок нет."

        total_distance = 0
        total_time_m   = 0

        for trip in self.trips:
            total_distance = total_distance + trip["distance"]
            total_time_m = total_time_m + trip["time"]

        # Переводим минуты в часы
        total_time_h = total_time_m / 60

        # Скорость 
        if total_time_h > 0:
            speed = total_distance / total_time_h
        else:
            speed = 0

        return (f"Владелец: {self.owner}\n"
                f"Общий путь: {total_distance} км\n"
                f"Общее время: {total_time_m} минут\n"
                f"Средняя скорость: {speed:.2f} км/ч") # Два знака после запятой (не целое число)

    def show_trips(self):
        if not self.trips:
            print("Поездок нет.")
            return

        print(f"--- Журнал поездок ({self.owner}) ---")
        for i, trip in enumerate(self.trips): # Выводит с нумерацией поездки
            print(f"{i}. {trip['name']} | Расстояние: {trip['distance']} км | Время: {trip['time']} мин")
        print("-" * 30) # Просто решил отделить 30 тире -

# Далее проверка
my_log = TripLog("Никита")

# Добавляем поездки
my_log.add_trip("На дачу", 30, 30)
my_log.add_trip("В соседний город", 90, 120)

# Показываем, что добавились
my_log.show_trips()

# Выводим сводку 
print(my_log.get_summary())

# Удаляем первую поездку (индекс 0)
print("\nУдаляем первую поездку")
my_log.remove_trip(0)

# Выводим новую сводку 
print(my_log.get_summary())


