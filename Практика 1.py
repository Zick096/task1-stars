import datetime

# Шаблоны цифр из звёздочек, как на электронном табло
DIGITS = {
    '0': ["***", "* *", "* *", "* *", "***"],
    '1': ["  *", "  *", "  *", "  *", "  *"],
    '2': ["***", "  *", "***", "*  ", "***"],
    '3': ["***", "  *", "***", "  *", "***"],
    '4': ["* *", "* *", "***", "  *", "  *"],
    '5': ["***", "*  ", "***", "  *", "***"],
    '6': ["***", "*  ", "***", "* *", "***"],
    '7': ["***", "  *", "  *", "  *", "  *"],
    '8': ["***", "* *", "***", "* *", "***"],
    '9': ["***", "* *", "***", "  *", "***"],
    ' ': ["   ", "   ", "   ", "   ", "   "]
}


def input_date():
    """Запрашивает у пользователя день, месяц, год и возвращает объект date."""
    while True:
        try:
            day = int(input("Введите день рождения (1-31): "))
            month = int(input("Введите месяц рождения (1-12): "))
            year = int(input("Введите год рождения (например, 1990): "))
            return datetime.date(year, month, day)
        except ValueError:
            print("Некорректная дата. Попробуйте снова.")


def get_weekday(birth_date):
    """Возвращает день недели на русском языке."""
    days_ru = ["понедельник", "вторник", "среда",
               "четверг", "пятница", "суббота", "воскресенье"]
    return days_ru[birth_date.weekday()]


def is_leap_year(year):
    """Проверяет, високосный ли год."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def calculate_age(birth_date):
    """Считает полное число лет на сегодня."""
    today = datetime.date.today()
    age = today.year - birth_date.year
    # Если день рождения ещё не наступил в этом году, вычитаем 1
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    return age


def print_star_date(birth_date):
    """Выводит дату в виде дд мм гггг, нарисованную звёздочками."""
    date_str = birth_date.strftime("%d %m %Y")  # например "01 02 1990"
    lines = [""] * 5
    for ch in date_str:
        pattern = DIGITS[ch]
        for i in range(5):
            lines[i] += pattern[i] + "  "  # добавляем пробел между цифрами
    for line in lines:
        print(line)


def main():
    print("=== Анализ даты рождения ===")
    birth_date = input_date()
    print("\nДата рождения:", birth_date.strftime("%d.%m.%Y"))
    print("День недели:", get_weekday(birth_date))
    print("Високосный год:", "да" if is_leap_year(birth_date.year) else "нет")
    print("Сейчас вам полных лет:", calculate_age(birth_date))
    print("\nДата на электронном табло:")
    print_star_date(birth_date)


if __name__ == "__main__":
    main()