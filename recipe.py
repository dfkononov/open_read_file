def read_recipes_file(filename):
    """
    Читает файл с рецептами, игнорируя пустые строки между блюдами.
    Возвращает словарь cook_book с точкой в единицах измерения.
    """
    cook_book = {}

    with open(filename, 'r', encoding='utf-8') as file:
        while True:
            # Читаем название блюда и СРАЗУ пропускаем все пустые строки,
            # которые могут встретиться до следующего названия.
            dish_name = file.readline().strip()
            while dish_name == '':
                dish_name = file.readline().strip()
                # Если файл закончился во время пропуска пустых строк,
                # dish_name станет пустой строкой, и мы выйдем из цикла.
                if not dish_name:
                    break

            # Если после пропуска пустых строк ничего не осталось, выходим из цикла
            if not dish_name:
                break

            # Читаем количество ингредиентов (предполагаем, что оно всегда на месте)
            count_ingredients = int(file.readline().strip())

            ingredients_list = []
            for _ in range(count_ingredients):
                ingredient_line = file.readline().strip()
                name, quantity, measure = ingredient_line.split(' | ')

                # Добавляем точку к единице измерения
                ingredients_list.append({
                    'ingredient_name': name,
                    'quantity': int(quantity),
                    'measure': f"{measure}."
                })

            cook_book[dish_name] = ingredients_list

    return cook_book


def print_cook_book(cook_book):
    """
    Выводит словарь в формате, идентичном требуемому в задании.
    """
    print("cook_book = {")
    for dish, ingredients in cook_book.items():
        print(f"  '{dish}': [")
        for ing in ingredients:
            print(
                f"    {{'ingredient_name': '{ing['ingredient_name']}', 'quantity': {ing['quantity']}, 'measure': '{ing['measure']}'}},")
        print("  ],")
    print("}")


if __name__ == "__main__":
    filename = 'recipes.txt'
    my_cook_book = read_recipes_file(filename)
    print_cook_book(my_cook_book)