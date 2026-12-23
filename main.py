"""Меню для запуску утиліт з набору."""
from utils.calculator import calculate
from utils.converter import celsius_to_fahrenheit, convert_length
from utils.password_gen import generate_password


def menu():
    print("1 - калькулятор")
    print("2 - конвертер (км -> м, °C -> °F)")
    print("3 - генератор пароля")
    choice = input("Оберіть утиліту: ").strip()
    if choice == "1":
        a = float(input("a = "))
        op = input("дія: ").strip()
        b = float(input("b = "))
        print("Результат:", calculate(a, op, b))
    elif choice == "2":
        km = float(input("Кілометри: "))
        print(km, "км =", convert_length(km, "km", "m"), "м")
        c = float(input("Температура, °C: "))
        print(c, "°C =", celsius_to_fahrenheit(c), "°F")
    elif choice == "3":
        print("Пароль:", generate_password(14, use_symbols=True))
    else:
        print("Немає такого пункту")


if __name__ == "__main__":
    menu()
