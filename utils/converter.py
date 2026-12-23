"""Конвертер одиниць довжини та температури."""

# Скільки метрів в одній одиниці
LENGTH = {"mm": 0.001, "cm": 0.01, "m": 1, "km": 1000, "in": 0.0254, "ft": 0.3048}


def convert_length(value, src, dst):
    """Переводить довжину з одиниці src в одиницю dst."""
    return value * LENGTH[src] / LENGTH[dst]


def celsius_to_fahrenheit(c):
    """Градуси Цельсія → Фаренгейта."""
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f):
    """Градуси Фаренгейта → Цельсія."""
    return (f - 32) * 5 / 9


if __name__ == "__main__":
    print("10 km =", convert_length(10, "km", "m"), "m")
    print("180 cm =", round(convert_length(180, "cm", "ft"), 2), "ft")
    print("25 °C =", celsius_to_fahrenheit(25), "°F")
