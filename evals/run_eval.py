from evals.cases import CASES
from ai import parse_phrase
from services import to_stored_unit
import time

SECONDS_PER_REQUEST = 4.1  # лимит бесплатного тарифа: 15 запросов в минуту

RED = "\033[91m"
GREEN = "\033[92m"
RESET = "\033[0m"


def to_stored(entry):
    # Сравниваем то, что попадёт в базу: 0.5 часа и 30 минут это одно и то же
    value, unit = to_stored_unit(entry["value"], entry["unit"])
    return {**entry, "value": value, "unit": unit}


def get_numbers(entries):
    return sorted((entry["unit"], entry["value"]) for entry in entries)


def get_full(entries):
    return sorted((entry["category"], entry["unit"], entry["value"]) for entry in entries)


def mark(ok):
    return f"{GREEN}совпало{RESET}" if ok else f"{RED}НЕ совпало{RESET}"


numbers_passed = 0
full_passed = 0
errors = 0
next_start = time.monotonic()

for case in CASES:
    time.sleep(max(0, next_start - time.monotonic()))
    next_start = time.monotonic() + SECONDS_PER_REQUEST
    try:
        result = parse_phrase(case["phrase"], case.get("categories"))
    except Exception as e:
        errors += 1
        print(f"{RED}Ошибка на фразе «{case['phrase']}»: {e}{RESET}")
        continue

    expected = [to_stored(entry) for entry in case["expected"]]
    actual = [to_stored(item.model_dump()) for item in result]

    numbers_ok = get_numbers(expected) == get_numbers(actual)
    full_ok = get_full(expected) == get_full(actual)
    numbers_passed += numbers_ok
    full_passed += full_ok

    print(f"Фраза: {case['phrase']}")
    print(f"Ожидали: {get_full(expected)}")
    print(f"Получили: {get_full(actual)}")
    print(f"Числа: {mark(numbers_ok)}, вместе с категорией: {mark(full_ok)}")
    print("_" * 90)

checked = len(CASES) - errors
print(f"Проверено фраз: {checked} из {len(CASES)}, ошибок API: {errors}")
if checked:
    print(f"Числа и единицы: {numbers_passed} из {checked} ({numbers_passed / checked * 100:.0f}%)")
    print(f"Вместе с категорией: {full_passed} из {checked} ({full_passed / checked * 100:.0f}%)")
