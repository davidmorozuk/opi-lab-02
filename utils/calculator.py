"""Простий калькулятор: чотири арифметичні дії над двома числами."""


def calculate(a, op, b):
    """Виконує дію op ('+', '-', '*', '/') над числами a і b."""
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise ZeroDivisionError("На нуль ділити не можна")
        return a / b
    raise ValueError(f"Невідома дія: {op}")


if __name__ == "__main__":
    x = float(input("Перше число: "))
    action = input("Дія (+ - * /): ").strip()
    y = float(input("Друге число: "))
    print("Результат:", calculate(x, action, y))
