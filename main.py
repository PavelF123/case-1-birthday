from datetime import date

DAYS_OF_WEEK = (
    "Понедельник",
    "Вторник",
    "Среда",
    "Четверг",
    "Пятница",
    "Суббота",
    "Воскресенье",
)

DIGITS = {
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


def get_day_of_week(birth_date):
    return DAYS_OF_WEEK[birth_date.weekday()]


def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def calculate_age(birth_date):
    today = date.today()
    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    return age


def print_digital_date(birth_date):
    date_str = f"{birth_date.day:02d} {birth_date.month:02d} {birth_date.year:04d}"
    for row in range(5):
        line = []
        for ch in date_str:
            line.append(DIGITS[ch][row])
        print("  ".join(line))


def get_birth_date():
    while True:
        try:
            day = int(input("Введите день рождения (1-31): "))
            month = int(input("Введите месяц рождения (1-12): "))
            year = int(input("Введите год рождения (например, 2003): "))
            birth_date = date(year, month, day)
        except ValueError:
            print("Некорректная дата. Попробуйте ввести значения ещё раз.\n")
            continue

        if birth_date > date.today():
            print("Дата рождения не может быть больше текущей даты.\n")
            continue

        return birth_date


def main():
    birth_date = get_birth_date()
    weekday = get_day_of_week(birth_date)
    leap_text = "високосный" if is_leap_year(birth_date.year) else "невисокосный"
    age = calculate_age(birth_date)

    print(f"\nДата рождения: {birth_date.strftime('%d.%m.%Y')}")
    print(f"День недели: {weekday}")
    print(f"{birth_date.year} год — {leap_text}.")
    print(f"Полных лет: {age}")
    print("\nДата рождения на электронном табло:")
    print_digital_date(birth_date)


if __name__ == "__main__":
    main()
