"""
ПРАКТИЧЕСКАЯ РАБОТА 10. ПЕРЕСЧЁТ КУЛИНАРНОГО РЕЦЕПТА
Тема: композиция и независимые копии объектов.

Идея:
- Ingredient — ингредиент с названием, количеством и единицей измерения.
- Recipe — рецепт, который содержит список ингредиентов.
- scaled_to() создаёт НОВЫЙ рецепт и НОВЫЕ ингредиенты. Исходный рецепт не портится.
"""


class Ingredient:
    def __init__(self, name, quantity, unit):
        self.name = name
        self.quantity = quantity
        self.unit = unit


class Recipe:
    def __init__(self, name, portions):
        self.name = name
        self.portions = portions
        self.ingredients = []

    def add_ingredient(self, ingredient):
        self.ingredients.append(ingredient)

    def show(self):
        print(f"\n{name_for_print(self.name)} — на {self.portions} порц.")
        for ingredient in self.ingredients:
            print(f"{ingredient.name}: {ingredient.quantity} {ingredient.unit}")

    def scaled_to(self, new_portions):
        factor = new_portions / self.portions
        new_recipe = Recipe(self.name, new_portions)
        for ingredient in self.ingredients:
            # Создаём отдельный объект Ingredient, а не используем старый.
            new_ingredient = Ingredient(
                ingredient.name,
                ingredient.quantity * factor,
                ingredient.unit
            )
            new_recipe.add_ingredient(new_ingredient)
        return new_recipe


def name_for_print(value):
    return value


# ДЕМОНСТРАЦИЯ
recipe = Recipe("Блины", 4)
recipe.add_ingredient(Ingredient("Мука", 300, "г"))
recipe.add_ingredient(Ingredient("Яйца", 2, "шт."))
recipe.show()

big_recipe = recipe.scaled_to(6)
big_recipe.show()                   # Мука 450 г, яйца 3 шт.

# Изменим муку в новом рецепте. Исходное количество останется 300 г.
big_recipe.ingredients[0].quantity = 500
print("\nПосле изменения нового рецепта:")
recipe.show()
big_recipe.show()

# Добавим ингредиент в исходный рецепт и пересчитаем ещё раз.
recipe.add_ingredient(Ingredient("Сахар", 40, "г"))
print("\nНовый пересчёт после добавления сахара в исходный рецепт:")
recipe.scaled_to(6).show()
