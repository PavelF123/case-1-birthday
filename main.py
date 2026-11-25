from datetime import date

DAYS_OF_WEEK_RU = (
    "Понедельник",
    "Вторник",
    "Среда",
    "Четверг",
    "Пятница",
    "Суббота",
    "Воскресенье",
)

DIGIT_PATTERNS = {
    "0": [
        " *** ",
        "*   *",
        "*   *",
        "*   *",
        " *** ",
    ],
    "1": [
        "  *  ",
        " **  ",
        "  *  ",
        "  *  ",
        " *** ",
    ],
    "2": [
        " *** ",
        "*   *",
        "  ** ",
        " *   ",
        "*****",
    ],
    "3": [
        " *** ",
        "*   *",
        "  ** ",
        "*   *",
        " *** ",
    ],
    "4": [
        "*   *",
        "*   *",
        "*****",
        "    *",
        "    *",
    ],
    "5": [
        "*****",
        "*    ",
        "**** ",
        "    *",
        "**** ",
    ],
    "6": [
        " *** ",
        "*    ",
        "**** ",
        "*   *",
        " *** ",
    ],
    "7": [
        "*****",
        "    *",
        "   * ",
        "  *  ",
        " *   ",
    ],
    "8": [
        " *** ",
        "*   *",
        " *** ",
        "*   *",
        " *** ",
    ],
    "9": [
        " *** ",
        "*   *",
        " ****",
        "    *",
        " *** ",
    ],
    " ": [
        "   ",
        "   ",
        "   ",
        "   ",
        "   ",
    ],
}


def get_day_of_week(birth_date: date) -> str:
    """Определяет день недели по дате рождения."""
    return DAYS_OF_WEEK_RU[birth_date.weekday()]


def is_leap_year(year: int) -> bool:
    """Определяет, является ли переданный год високосным."""
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def calculate_age(birth_date: date, current_date: date | None = None) -> int:
    """Вычисляет полное количество лет пользователя на текущую дату."""
    today = current_date or date.today()
    years = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        years -= 1
    return years


def format_digital_date(birth_date: date) -> str:
    """Формирует строковое представление даты дд мм гггг звёздочками (*)."""
    formatted = f"{birth_date.day:02d} {birth_date.month:02d} {birth_date.year:04d}"
    rows = []
    for row_idx in range(5):
        line_parts = [DIGIT_PATTERNS[ch][row_idx] for ch in formatted]
        rows.append("  ".join(line_parts))
    return "\n".join(rows)


def read_int(prompt: str) -> int:
    """Запрашивает у пользователя целое число с проверкой корректности ввода."""
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Ошибка: введите целое число.")


def get_user_birth_date() -> date:
    """Последовательно запрашивает день, месяц и год рождения и валидирует дату."""
    while True:
        day = read_int("Введите день вашего рождения (1-31): ")
        month = read_int("Введите месяц вашего рождения (1-12): ")
        year = read_int("Введите год вашего рождения (например, 2003): ")
        try:
            birth_date = date(year, month, day)
        except ValueError:
            print("Ошибка: такой календарной даты не существует. Повторите ввод.\n")
            continue

        if birth_date > date.today():
            print("Ошибка: дата рождения не может быть позже сегодняшней даты.\n")
            continue

        return birth_date


def main() -> None:
    print("=== Стилистическое преобразование даты рождения ===")
    birth_date = get_user_birth_date()

    weekday_name = get_day_of_week(birth_date)
    leap_status = "високосным" if is_leap_year(birth_date.year) else "невисокосным"
    age = calculate_age(birth_date)

    print(f"\nДата рождения: {birth_date.strftime('%d.%m.%Y')}")
    print(f"День недели рождения: {weekday_name}")
    print(f"{birth_date.year} год был {leap_status}.")
    print(f"Ваш текущий возраст (полных лет): {age}")
    print("\nДата рождения на электронном табло (дд мм гггг):")
    print(format_digital_date(birth_date))
    input("\nНажмите Enter для выхода...")


if __name__ == "__main__":
    main()
