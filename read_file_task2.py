def read_recipes_file(filename):
    """
    Читает файл с рецептами и возвращает словарь cook_book.
    Функция устойчива к пустым строкам в конце или между блоками.
    """
    cook_book = {}

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            while True:
                # Читаем первую строку для названия блюда
                dish_name = file.readline().strip()

                # 1. Пропускаем пустые строки перед названием блюда
                # Цикл продолжается, пока мы не найдем непустую строку или не дойдем до конца файла
                while dish_name == '':
                    new_line = file.readline()
                    # Если новая строка пустая (конец файла), выходим из цикла
                    if not new_line:
                        dish_name = None
                        break
                    dish_name = new_line.strip()

                # 2. Если после пропуска строк ничего не осталось, выходим из основного цикла
                if not dish_name:
                    break

                # 3. Читаем количество ингредиентов
                count_ingredients = int(file.readline().strip())

                ingredients_list = []
                for _ in range(count_ingredients):
                    ingredient_line = file.readline().strip()
                    # Защита на случай, если файл поврежден и строк меньше, чем заявлено
                    if not ingredient_line:
                        break

                    name, quantity, measure = ingredient_line.split(' | ')

                    ingredients_list.append({
                        'ingredient_name': name,
                        'quantity': int(quantity),
                        'measure': measure + '.'  # Добавляем точку к мере, как в примере
                    })

                cook_book[dish_name] = ingredients_list
    except FileNotFoundError:
        print(f"Ошибка: Файл '{filename}' не найден.")
        return {}  # Возвращаем пустой словарь, чтобы программа не упала

    return cook_book


def get_shop_list_by_dishes(dishes, person_count, cook_book):
    """
    Формирует список покупок для заданных блюд и количества персон.
    Складывает количество для повторяющихся ингредиентов.
    """
    shop_list = {}

    for dish in dishes:
        if dish not in cook_book:
            print(f"Блюдо '{dish}' не найдено. Пропускаем.")
            continue

        for ingredient in cook_book[dish]:
            ing_name = ingredient['ingredient_name']
            measure = ingredient['measure']
            # Умножаем базовое количество на число персон
            total_quantity = ingredient['quantity'] * person_count

            if ing_name in shop_list:
                # Если ингредиент уже есть в списке, суммируем количество
                shop_list[ing_name]['quantity'] += total_quantity
            else:
                # Если ингредиента нет, создаем новую запись
                shop_list[ing_name] = {'measure': measure, 'quantity': total_quantity}

    return shop_list


# --- Основная часть программы ---
if __name__ == "__main__":
    filename = 'recipes.txt'

    # 1. Читаем рецепты из файла (Задача №1)
    my_cook_book = read_recipes_file(filename)

    # Проверяем, удалось ли прочитать файл
    if not my_cook_book:
        print("Не удалось сформировать кулинарную книгу. Проверьте файл.")
    else:
        # 2. Формируем список покупок (Задача №2)
        # ВАЖНО: Исправлена опечатка в названии блюда!
        dishes_to_cook = ['Запеченный картофель', 'Омлет']
        people_count = 2

        shopping_list = get_shop_list_by_dishes(dishes_to_cook, people_count, my_cook_book)

        # 3. Выводим результат в формате словаря (как в задании)
        print("Результат:")
        print("{")
        for item, details in shopping_list.items():
            print(f"  '{item}': {{'measure': '{details['measure']}', 'quantity': {details['quantity']}}},")
        print("}")