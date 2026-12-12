import random
import sys
import time


def load_words(filename: str = 'words.txt') -> dict:
    """
    Загружает пары «слово, перевод» из текстового файла.

    :param filename: имя файла для загрузки (по умолчанию 'words.txt')
    :return: словарь {слово: перевод}
    """
    words = {}
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(',', 1)
                if len(parts) == 2:
                    word, translation = parts[0].strip(), parts[1].strip()
                    if word and translation:
                        words[word] = translation
    except FileNotFoundError:
        print(f"Ошибка: файл {filename} не найден.")
        sys.exit(1)
    return words


def save_words(words: dict, filename: str = 'words.txt') -> None:
    """
    Сохраняет словарь в текстовый файл в формате «слово, перевод».

    :param words: словарь {слово: перевод}
    :param filename: имя файла для сохранения (по умолчанию 'words.txt')
    """
    with open(filename, 'w', encoding='utf-8') as f:
        for word, translation in words.items():
            f.write(f"{word}, {translation}\n")
    print(f"Было сохранено {len(words)} слов в файл {filename}.")




def show_all_words(words: dict) -> None:
    """
    Выводит все пары «слово - перевод» одной строкой через '; '.

    :param words: словарь {слово: перевод}
    """
    output = '; '.join(f"{word} - {translation}" for word, translation in words.items())
    print(output)


def add_words(words: dict) -> None:
    """
    Интерактивно добавляет новые пары «слово — перевод» в словарь.
    Для завершения нужно ввести СТОП.

    :param words: словарь {слово: перевод}, изменяется по месту
    """
    print("Чтобы закончить, введите СТОП")
    while True:
        word = input("Введите слово: ").strip()
        if word.lower() == 'стоп':
            break
        translation = input("Введите перевод: ").strip()
        if translation.lower() == 'стоп':
            break
        words[word] = translation