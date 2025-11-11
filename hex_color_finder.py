import re
from pathlib import Path
import argparse
import sys

# Компилируем регулярное выражение один раз для эффективности
HEX_COLOR_PATTERN = re.compile(r'#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b')


def find_hex_colors_in_text(text: str) -> list[str]:
    """
    Ищет все HEX-цвета в переданном тексте.

    Args:
        text (str): входной текст (строка).

    Returns:
        list[str]: список найденных HEX-цветов.
    """
    return HEX_COLOR_PATTERN.findall(text)


def find_hex_colors_from_user_input() -> list[str]:
    """Получает строку от пользователя и ищет в ней HEX-цвета."""
    user_input = input("Введите текст для поиска HEX-цветов: ")
    return find_hex_colors_in_text(user_input)


def find_hex_colors_from_url(url: str) -> list[str]:
    import requests  # локальный импорт
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return find_hex_colors_in_text(response.text)


def find_hex_colors_from_file(file_path: str) -> list[str]:
    """Читает файл и ищет HEX-цвета."""
    path = Path(file_path)
    if not path.is_file():
        raise FileNotFoundError(f"Файл не найден: {file_path}")
    content = path.read_text(encoding='utf-8')
    return find_hex_colors_in_text(content)


def main():
    parser = argparse.ArgumentParser(
        description="Поиск синтаксически корректных HEX-цветов в тексте, файле или веб-странице."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "-t", "--text",
        metavar="TEXT",
        help="Текст для поиска HEX-цветов (в кавычках, если с пробелами)."
    )
    group.add_argument(
        "-f", "--file",
        metavar="FILE",
        help="Путь к локальному файлу для анализа."
    )
    group.add_argument(
        "-u", "--url",
        metavar="URL",
        help="URL веб-страницы для анализа."
    )
    group.add_argument(
        "-i", "--interactive",
        action="store_true",
        help="Интерактивный ввод текста от пользователя."
    )

    args = parser.parse_args()

    try:
        if args.text is not None:
            colors = find_hex_colors_in_text(args.text)
        elif args.file is not None:
            colors = find_hex_colors_from_file(args.file)
        elif args.url is not None:
            colors = find_hex_colors_from_url(args.url)
        elif args.interactive:
            colors = find_hex_colors_from_user_input()
        else:
            parser.print_help()
            sys.exit(1)

        # Вывод результата
        if colors:
            print("Найдены HEX-цвета:")
            for color in colors:
                print(color)
        else:
            print("HEX-цвета не найдены.")

    except FileNotFoundError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()