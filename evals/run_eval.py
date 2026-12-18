from evals.cases import CASES
from ai import parse_phrase
import time

def to_pair(entry):
    return (entry["unit"], entry["value"])

RED = "\033[91m"
GREEN = "\033[92m"
RESET = "\033[0m"

passed = 0
errors = 0

for case in CASES:
    time.sleep(4) #You can put any delay. Depends on your quota
    try:
        result = parse_phrase(case["phrase"])
        parsed_result = [item.model_dump() for item in result]
        expected = case["expected"]

        expected_pairs = sorted([to_pair(item) for item in expected])
        actual_pairs = sorted([to_pair(item) for item in parsed_result])

        print(f"1.Phrase: {case["phrase"]}")
        print(f"2.Expected: {expected_pairs}")
        print(f"3.Actual: {actual_pairs}")
        if expected_pairs == actual_pairs:
            passed += 1
            print(f"{GREEN}4.Совпало{RESET}")
        else:
            print(f"{RED}4.НЕ совпало{RESET}")
        print("_____________________________________________________________________________________________")
    except Exception as e:
        errors += 1
        print(f"{RED}Ошибка на фразе «{case['phrase']}»: {e}{RESET}")
        continue
checked = len(CASES) - errors
print(f"Итого: {passed} из {checked}, ошибок API: {errors}")
print(f"Точность: {passed / checked * 100:.0f}%")