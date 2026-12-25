"""
ПРАКТИЧЕСКАЯ РАБОТА 12. ВЫДАЧА ОБОРУДОВАНИЯ СТУДЕНТАМ
Тема: связи между объектами разных классов.

Идея:
- Equipment описывает предмет оборудования.
- Student описывает студента.
- LendingDesk хранит оборудование и словарь: предмет -> студент, которому его выдали.
"""


class Equipment:
    def __init__(self, number, name):
        self.number = number
        self.name = name

    def __str__(self):
        return f"{self.name} (№ {self.number})"


class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id


class LendingDesk:
    def __init__(self, equipment_list):
        self.equipment = equipment_list
        self.issued = {}              # Ключ — предмет, значение — студент

    def issue(self, equipment, student):
        if equipment not in self.equipment:
            print("Такого предмета нет в списке оборудования.")
            return False
        if equipment in self.issued:
            print(f"{equipment} уже выдано студенту {self.issued[equipment].name}.")
            return False
        self.issued[equipment] = student
        print(f"{equipment} выдано студенту {student.name}.")
        return True

    def return_item(self, equipment):
        if equipment not in self.issued:
            print("Этот предмет сейчас не выдан.")
            return False
        student = self.issued.pop(equipment)
        print(f"{equipment} возвращено студентом {student.name}.")
        return True

    def show_free(self):
        print("\nСвободное оборудование:")
        for item in self.equipment:
            if item not in self.issued:
                print(item)

    def show_student_items(self, student):
        print(f"\nОборудование у студента {student.name}:")
        found = False
        for item, owner in self.issued.items():
            if owner is student:
                print(item)
                found = True
        if not found:
            print("Нет выданного оборудования.")


# ДЕМОНСТРАЦИЯ
anna = Student("Анна", "S1")
boris = Student("Борис", "S2")
projector = Equipment(1, "Проектор")
adapter = Equipment(2, "Адаптер")
mouse = Equipment(3, "Мышь")

desk = LendingDesk([projector, adapter, mouse])
desk.issue(projector, anna)
desk.issue(adapter, anna)
desk.issue(projector, boris)         # Не получится: проектор уже выдан

desk.return_item(projector)
desk.issue(projector, boris)         # Теперь выдача возможна

desk.show_student_items(anna)
desk.show_student_items(boris)
desk.show_free()
