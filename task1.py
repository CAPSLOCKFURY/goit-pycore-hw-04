from typing import Tuple


def total_salary(path: str) -> Tuple[float, float]:
    salary_sum = 0
    number_of_employees = 0
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:  # пропускаємо порожні рядки
                    continue
                try:
                    name, salary = line.split(",")
                    salary_sum += int(salary)
                    number_of_employees += 1
                except ValueError:
                    # якщо рядок некоректний (немає зарплати чи коми), пропускаємо
                    continue

        average_salary = salary_sum / number_of_employees if number_of_employees > 0 else 0
        return salary_sum, average_salary
    except FileNotFoundError:
        print(f"File {path} not found.")
        return 0, 0

total, average = total_salary("salary.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
