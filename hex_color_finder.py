import re
import requests
from urllib.parse import urlparse

# Предкомпилированное регулярное выражение
HEX_COLOR_RE = re.compile(r'#([0-9A-Fa-f]{3}|[0-9A-Fa-f]{6})\b')

def is_valid_hex_color(value: str) -> bool:
    """Проверяет, является ли строка корректным HEX-цветом."""
    if not isinstance(value, str):
        return False
    stripped = value.strip()
    return bool(re.fullmatch(r'#([0-9A-Fa-f]{3}|[0-9A-Fa-f]{6})', stripped))

def find_hex_colors_in_text(text: str) -> list:
    """Находит все HEX-цвета в тексте."""
    if not isinstance(text, str):
        return []
    matches = HEX_COLOR_RE.findall(text)
    return [f'#{match}' for match in matches]


def find_hex_colors_from_url(url: str) -> list:
    """Загружает веб-страницу и ищет HEX-цвета."""
    parsed = urlparse(url)
    if not parsed.scheme:
        url = 'https://' + url

    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return find_hex_colors_in_text(response.text)


def find_hex_colors_in_file(filepath: str) -> list:
    """
    Читает локальный файл и ищет в нём HEX-цвета.

    Args:
        filepath (str): Путь к файлу

    Returns:
        list: Список найденных HEX-цветов

    Raises:
        FileNotFoundError, PermissionError, UnicodeDecodeError — передаются выше
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    return find_hex_colors_in_text(content)


def main():
    print("1. Проверить отдельный HEX-цвет (ввод с клавиатуры)")
    print("2. Найти HEX-цвета на веб-странице по URL")
    print("3. Найти HEX-цвета в локальном файле")

    try:
        choice = input("\nВыберите режим (1/2/3): ").strip()

        if choice == '1':
            user_input = input("Введите цвет (например, #FF5733): ").strip()
            if is_valid_hex_color(user_input):
                print(f"'{user_input}' — корректный HEX-цвет")
            else:
                print(f"'{user_input}' — НЕ является корректным HEX-цветом")

        elif choice == '2':
            url = input("Введите URL (например, example.com): ").strip()
            if not url:
                print("URL не может быть пустым")
                return
            print(f"Загрузка страницы: {url}...")
            colors = find_hex_colors_from_url(url)
            _print_colors(colors)

        elif choice == '3':
            filepath = input("Введите путь к файлу: ").strip()
            if not filepath:
                print("Путь не может быть пустым")
                return
            print(f"Чтение файла: {filepath}...")
            colors = find_hex_colors_in_file(filepath)
            _print_colors(colors)

        else:
            print("Неверный выбор. Используйте 1, 2 или 3.")

    except FileNotFoundError:
        print("Файл не найден. Проверьте путь.")
    except PermissionError:
        print("Нет прав на чтение файла.")
    except UnicodeDecodeError:
        print("Файл содержит недекодируемые символы (попробуйте другой формат).")
    except requests.RequestException as e:
        print(f"Ошибка при работе с URL: {e}")
    except KeyboardInterrupt:
        print("\n\nПрограмма прервана пользователем.")
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")


def _print_colors(colors: list):
    """Вспомогательная функция для вывода найденных цветов."""
    if colors:
        unique_colors = list(dict.fromkeys(colors))[:15]  # убрать дубли, макс. 15
        print(f"\nНайдено {len(colors)} уникальных цветов")
        for color in unique_colors:
            print(f"  {color}")
        if len(colors) > 15:
            print(f"  ... и ещё {len(colors) - 15} цветов")
    else:
        print("На странице/в файле не найдено корректных HEX-цветов.")


if __name__ == "__main__":
    main()
