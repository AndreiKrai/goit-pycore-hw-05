import re
from collections.abc import Callable


def generator_numbers(text: str):
    # Regex pattern to find integers and decimal numbers
    pattern = r'\b\d+\.?\d*\b'
    for match in re.finditer(pattern, text):
        number = match.group()
        print(f"Знайдено число: {number}")
        yield float(number)

def sum_profit(text: str, func: Callable) -> float:
    total = 0
    for number in func(text):
        total += number
    return total

text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")