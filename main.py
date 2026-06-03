from datetime import datetime

# Функция для определения дня недели по дате рождения
def get_day_of_week(day, month, year):
    date = datetime(year, month, day)
    days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
    return days[date.weekday()]

# Функция для проверки, является ли год високосным
def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

# Функция для расчёта возраста пользователя
def calculate_age(birth_year):
    current_year = datetime.now().year
    return current_year - birth_year

# Функция для преобразования цифры в звёздочки (как на электронном табло)
def digit_to_stars(digit):
    digits_map = {
        '0': [' *** ', '*   *', '*   *', '*   *', ' *** '],
        '1': ['  *  ', '  *  ', '  *  ', '  *  ', '  *  '],
        '2': [' *** ', '*   *', ' *** ', '*    ', ' *** '],
        '3': [' *** ', '*   *', ' *** ', '*   *', ' *** '],
        '4': ['*   *', '*   *', ' *** ', '    *', '    *'],
        '5': [' *** ', '*    ', ' *** ', '*   *', ' *** '],
        '6': [' *** ', '*    ', ' *** ', '*   *', ' *** '],
        '7': [' *** ', '    *', '    *', '    *', '    *'],
        '8': [' *** ', '*   *', ' *** ', '*   *', ' *** '],
        '9': [' *** ', '*   *', ' *** ', '    *', ' *** ']
    }
    return digits_map[digit]

# Функция для преобразования всей даты в звёздочки
def date_to_stars(day, month, year):
    date_str = f"{day:02d}{month:02d}{year}"
    lines = [[] for _ in range(5)]  # 5 строк для электронного табло
    for digit in date_str:
        digit_lines = digit_to_stars(digit)
        for i in range(5):
            lines[i].append(digit_lines[i])
    return [' '.join(line) for line in lines]

# Основная программа
def main():
    print("Программа для анализа даты рождения")
    
    # Запрашиваем у пользователя данные
    day = int(input("Введите день рождения (1-31): "))
    month = int(input("Введите месяц рождения (1-12): "))
    year = int(input("Введите год рождения (например, 1990): "))
    
    # Определяем день недели
    day_of_week = get_day_of_week(day, month, year)
    print(f"День недели: {day_of_week}")
    
    # Проверяем, високосный ли год
    if is_leap_year(year):
        print(f"Год {year} — високосный")
    else:
        print(f"Год {year} — не високосный")
    
    # Рассчитываем возраст
    age = calculate_age(year)
    print(f"Возраст пользователя: {age} лет")
    
    # Выводим дату в формате звёздочек
    print("\nДата рождения на электронном табло:")
    star_date = date_to_stars(day, month, year)
    for line in star_date:
        print(line)

if __name__ == "__main__":
    main()