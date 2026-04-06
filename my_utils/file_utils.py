"""Функции для работы с файлами"""

def read_file(filepath):
    """Читает содержимое файла и возвращает строку"""
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        return f"Ошибка: файл {filepath} не найден"

def write_file(filepath, content):
    """Записывает содержимое в файл"""
    with open(filepath, 'w', encoding='utf-8') as file:
        file.write(content)
    return f"Файл {filepath} успешно записан"

def append_to_file(filepath, content):
    """Добавляет содержимое в конец файла"""
    with open(filepath, 'a', encoding='utf-8') as file:
        file.write(content)
    return f"Данные добавлены в файл {filepath}"

def count_lines(filepath):
    """Считает количество строк в файле"""
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return len(file.readlines())
    except FileNotFoundError:
        return 0