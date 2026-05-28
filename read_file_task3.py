import os


def merge_files(file_list, output_filename):
    """
    Объединяет файлы из списка file_list в один файл output_filename.
    Содержимое сортируется по количеству строк в исходных файлах.

    :param file_list: Список имен файлов для объединения (например: ['1.txt', '2.txt'])
    :param output_filename: Имя итогового файла (например: 'result.txt')
    """
    # --- ШАГ 1: Собираем информацию о файлах (имя и количество строк) ---
    files_data = []

    for file_name in file_list:
        # Проверяем, существует ли файл, чтобы избежать ошибки
        if not os.path.exists(file_name):
            print(f"Файл {file_name} не найден. Пропускаем.")
            continue

        with open(file_name, 'r', encoding='utf-8') as f:
            # Считаем количество строк
            lines = f.readlines()
            line_count = len(lines)

            # Сохраняем данные как кортеж (имя, количество)
            files_data.append((file_name, line_count, lines))

    if not files_data:
        print("Нет данных для объединения.")
        return

    # --- ШАГ 2: Сортируем список файлов по количеству строк (по возрастанию) ---
    # Функция sorted вернет новый список, отсортированный по второму элементу (index=1)
    sorted_files = sorted(files_data, key=lambda x: x[1])

    # --- ШАГ 3 и 4: Записываем данные в итоговый файл ---
    with open(output_filename, 'w', encoding='utf-8') as outfile:
        for file_name, line_count, content_lines in sorted_files:
            # Записываем служебную информацию: имя файла
            outfile.write(f"{file_name}\n")
            # Записываем служебную информацию: количество строк
            outfile.write(f"{line_count}\n")

            # Записываем само содержимое файла
            # Используем .writelines(), так как у нас уже есть список строк
            outfile.writelines(content_lines)

            # Добавляем пустую строку между блоками разных файлов для красоты
            outfile.write("\n")

    print(f"Файлы успешно объединены в {output_filename}")


# --- Пример использования ---
if __name__ == "__main__":
    # 1. Создаем тестовые файлы с вашим примером
    # Это нужно только для демонстрации, в реальной задаче файлы уже есть
    with open('1.txt', 'w', encoding='utf-8') as f:
        f.write("Строка номер 1 файла номер 1\nСтрока номер 2 файла номер 1\n")

    with open('2.txt', 'w', encoding='utf-8') as f:
        f.write("Строка номер 1 файла номер 2\n")

    # 2. Указываем список файлов для объединения и имя итогового файла
    files_to_merge = ['1.txt', '2.txt']
    result_file = 'result.txt'

    # 3. Вызываем функцию
    merge_files(files_to_merge, result_file)

    # 4. Выводим результат на экран для проверки
    print("\n--- СОДЕРЖИМОЕ ИТОГОВОГО ФАЙЛА ---")
    with open(result_file, 'r', encoding='utf-8') as f:
        print(f.read())