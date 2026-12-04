"""Модуль для обліку та базового аналізу оцінок студентів."""

from typing import Dict, List


def add_grade(gradebook: Dict[str, List[float]], student: str, grade: float) -> None:
    """Додає оцінку студенту до журналу.

    Args:
        gradebook: Словник формату ``{ім'я_студента: [оцінки]}``.
        student: Ім'я або прізвище студента (непорожній рядок).
        grade: Оцінка в діапазоні від 0 до 100 включно.

    Raises:
        ValueError: Якщо ім'я порожнє або оцінка поза межами [0, 100].
    """
    if not student or not student.strip():
        raise ValueError("Ім'я студента не може бути порожнім.")
    if not (0 <= grade <= 100):
        raise ValueError("Оцінка має бути в діапазоні від 0 до 100.")
    gradebook.setdefault(student.strip(), []).append(float(grade))


def calculate_average(grades: List[float]) -> float:
    """Обчислює середнє арифметичне значення списку оцінок.

    Args:
        grades: Список числових оцінок.

    Returns:
        Середнє значення, округлене до 2 знаків після коми.

    Raises:
        ValueError: Якщо список оцінок порожній.
    """
    if not grades:
        raise ValueError("Список оцінок не може бути порожнім.")
    return round(sum(grades) / len(grades), 2)


def get_letter_grade(score: float) -> str:
    """Перетворює числову оцінку (0-100) у літерну шкалу ECTS.

    Args:
        score: Числова оцінка від 0 до 100.

    Returns:
        Літерна оцінка ('A', 'B', 'C', 'D', 'E', 'F').

    Raises:
        ValueError: Якщо оцінка поза межами [0, 100].
    """
    if not (0 <= score <= 100):
        raise ValueError("Оцінка має бути в діапазоні від 0 до 100.")
    if score >= 90:
        return "A"
    if score >= 82:
        return "B"
    if score >= 74:
        return "C"
    if score >= 64:
        return "D"
    if score >= 60:
        return "E"
    return "F"


def calculate_median(grades: List[float]) -> float:
    """Обчислює медіану списку оцінок.

    Args:
        grades: Список числових оцінок.

    Returns:
        Медіанне значення, округлене до 2 знаків після коми.

    Raises:
        ValueError: Якщо список оцінок порожній.
    """
    if not grades:
        raise ValueError("Список оцінок не може бути порожнім.")
    sorted_grades = sorted(grades)
    n = len(sorted_grades)
    mid = n // 2
    if n % 2 == 1:
        return round(float(sorted_grades[mid]), 2)
    return round((sorted_grades[mid - 1] + sorted_grades[mid]) / 2.0, 2)


def get_top_students(
    gradebook: Dict[str, List[float]], threshold: float = 90.0
) -> List[str]:
    """Повертає відсортований список студентів із середнім балом не нижче порогу.

    Args:
        gradebook: Словник журналу оцінок.
        threshold: Мінімальний середній бал для потрапляння до списку (за замовчуванням 90.0).

    Returns:
        Відсортований за алфавітом список імен студентів.
    """
    top = []
    for student, grades in gradebook.items():
        if grades and calculate_average(grades) >= threshold:
            top.append(student)
    return sorted(top)


def generate_summary(gradebook: Dict[str, List[float]]) -> Dict[str, dict]:
    """Формує зведену статистику по кожному студенту в журналі.

    Args:
        gradebook: Словник журналу оцінок.

    Returns:
        Словник зі статистикою: кількість оцінок, середній бал, медіана та оцінка ECTS.
    """
    summary: Dict[str, dict] = {}
    for student, grades in gradebook.items():
        if not grades:
            continue
        avg = calculate_average(grades)
        summary[student] = {
            "count": len(grades),
            "average": avg,
            "median": calculate_median(grades),
            "ects": get_letter_grade(avg),
        }
    return summary
