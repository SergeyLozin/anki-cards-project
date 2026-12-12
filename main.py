"""Консольное приложение для изучения иностранных слов по принципу Anki."""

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
                    word = parts[0].strip()
                    translation = parts[1].strip()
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
    pairs = [f"{word} - {translation}" for word, translation in words.items()]
    print('; '.join(pairs))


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


def ask_and_check(word: str, correct: str) -> tuple:
    """
    Спрашивает перевод слова и проверяет его.

    :param word: слово для перевода
    :param correct: правильный перевод
    :return: (флаг выхода, флаг правильности, время ответа)
    """
    print(f"Ваше слово: {word}")
    start = time.time()
    answer = input("Ваш перевод: ").strip()
    end = time.time()

    if answer.lower() == 'стоп':
        return True, False, 0.0

    answer_time = end - start
    is_correct = answer.lower() == correct.strip().lower()
    return False, is_correct, answer_time


def print_statistics(score: int, total_time: float) -> None:
    """
    Выводит итоговую статистику игры.

    :param score: количество правильных ответов
    :param total_time: общее время игры в секундах
    """
    if score > 0:
        avg_time = round(total_time / score, 2)
        avg_str = f"{avg_time:.2f} сек."
    else:
        avg_str = "—"
    print(f"Ваш итоговый счёт: {score}")
    print(f"Время игры: {total_time:.2f} секунд "
          f"(среднее время: {avg_str})")


def start_game(words: dict) -> None:
    """
    Запускает обычный игровой режим: пользователь переводит случайные слова.

    :param words: словарь {слово: перевод}
    """
    if not words:
        print("Словарь пуст. Нечего тренировать.")
        return

    print("Чтобы закончить, введите СТОП")
    score = 0
    total_time = 0.0
    word_list = list(words.items())

    while True:
        word, correct = random.choice(word_list)
        should_exit, is_correct, answer_time = ask_and_check(word, correct)

        if should_exit:
            break

        total_time += answer_time

        if is_correct:
            score += 1
            print(f"Верно! Время на ответ: {answer_time:.2f} секунд")
        else:
            print(f"Неправильно, правильный ответ: {correct} "
                  f"(Время на ответ: {answer_time:.2f} секунд)")

    print("Спасибо за игру!")
    print_statistics(score, total_time)


def train_until_mistake(words: dict) -> None:
    """
    Запускает режим «до первой ошибки».

    :param words: словарь {слово: перевод}
    """
    print("Режим: игра до первой ошибки! Чтобы выйти вручную, введите СТОП")
    if not words:
        print("Словарь пуст. Нечего тренировать.")
        return

    score = 0
    total_time = 0.0
    word_list = list(words.items())

    while True:
        word, correct = random.choice(word_list)
        should_exit, is_correct, answer_time = ask_and_check(word, correct)

        if should_exit:
            print("Выход из режима по запросу пользователя.")
            break

        total_time += answer_time

        if is_correct:
            score += 1
            print(f"Верно! Всего очков: {score} "
                  f"(ответ за {answer_time:.2f} секунд)")
        else:
            print(f"Ошибка! Неверно. Правильный ответ: {correct}")
            break

    print_statistics(score, total_time)


def main() -> None:
    """Главное меню программы. Загружает словарь и запускает цикл."""
    words = load_words()
    print(f"Было загружено {len(words)} слов из файла words.txt")

    while True:
        print("\nМеню:")
        print("    1. Начать игру")
        print("    2. Добавить слова")
        print("    3. Тренировка до первой ошибки")
        print("    4. Вывод всех слов")
        print("    5. Выход")

        choice = input("Пункт меню: ").strip()

        if choice == '1':
            start_game(words)
        elif choice == '2':
            add_words(words)
        elif choice == '3':
            train_until_mistake(words)
        elif choice == '4':
            show_all_words(words)
        elif choice == '5':
            save_words(words)
            sys.exit(0)
        else:
            print("Неизвестный пункт меню. Попробуйте снова.")


if __name__ == '__main__':
    main()
# force update
# force update
