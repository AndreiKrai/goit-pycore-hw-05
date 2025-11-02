import sys
import os
from collections import Counter
from typing import Optional

def parse_log_line(line: str) -> dict:
    parts = line.split(" ", 3)
    if len(parts) < 4:
        return {"error": "Invalid log line", "raw": line}

    date, time, level, message = parts
    return {
        "date": date,
        "time": time,
        "level": level,
        "message": message
    }


def load_logs(file_path: str) -> list:
    logs = []
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                if line.strip():  # Пропускаємо порожні рядки
                    line_parsed = parse_log_line(line)
                    if "error" not in line_parsed:
                        logs.append(line_parsed)
        return logs
    except FileNotFoundError:
        print(f"❌ Помилка: Файл '{file_path}' не знайдено")
        sys.exit(1)
    except PermissionError:
        print(f"❌ Помилка: Немає прав для читання файлу '{file_path}'")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Помилка при читанні файлу: {e}")
        sys.exit(1)

def filter_logs_by_level(logs: list, level: str) -> list:
    level_upper = level.upper()
    return [log for log in logs if log["level"] == level_upper]

def count_logs_by_level(logs: list) -> dict:
    levels = [log["level"] for log in logs ]
    return dict(Counter(levels))

def display_log_counts(counts: dict):
    # """
    # Виводить статистику логів у вигляді таблиці.
    # """
    print("Рівень логування | Кількість")
    print("-----------------|----------")
    for level, count in counts.items():
        print(f"{level:<17}| {count}")


def display_log_details(logs: list, level: str) -> None:
    """
    Виводить деталі логів для конкретного рівня.
    
    Args:
        logs: список логів
        level: рівень логування для відображення
    """
    filtered = filter_logs_by_level(logs, level)
    
    if filtered:
        print(f"\nДеталі логів для рівня '{level.upper()}':")
        for log in filtered:
            print(f"{log['date']} {log['time']} - {log['message']}")
    else:
        print(f"\n⚠️  Записів для рівня '{level.upper()}' не знайдено.")



def main():
    """Головна функція скрипта."""
    # Перевірка аргументів командного рядка
    if len(sys.argv) < 2:
        print("❌ Помилка: Не вказано шлях до файлу логів")
        print("\nВикористання:")
        print("  python load_logs.py <шлях_до_файлу> [рівень_логування]")
        print("\nПриклади:")
        print("  python load_logs.py logfile.log")
        sys.exit(1)
    
    file_path = sys.argv[1]
    level_filter: Optional[str] = sys.argv[2] if len(sys.argv) > 2 else None
    
    # Завантаження логів
    print(f"📂 Завантаження логів з файлу: {file_path}")
    logs = load_logs(file_path)
    
    if not logs:
        print("⚠️  Файл порожній або не містить валідних записів логів.")
        sys.exit(1)
    
    print(f"✅ Завантажено {len(logs)} записів логів")
    
    # Підрахунок і виведення статистики
    counts = count_logs_by_level(logs)
    display_log_counts(counts)
    
    # Якщо вказано рівень, виводимо деталі
    if level_filter:
        display_log_details(logs, level_filter)


            

if __name__ == "__main__":
    main()