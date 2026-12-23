"""Генератор випадкових паролів."""
import secrets
import string


def generate_password(length=12, use_digits=True, use_symbols=False):
    """Повертає випадковий пароль заданої довжини."""
    alphabet = string.ascii_letters
    if use_digits:
        alphabet += string.digits
    if use_symbols:
        alphabet += "!@#$%^&*"
    return "".join(secrets.choice(alphabet) for _ in range(length))


if __name__ == "__main__":
    for _ in range(3):
        print(generate_password(14, use_symbols=True))
