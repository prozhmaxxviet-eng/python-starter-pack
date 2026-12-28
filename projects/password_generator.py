import random
import string


def generate_password(length: int = 12, use_symbols: bool = True) -> str:
    alphabet = string.ascii_letters + string.digits
    if use_symbols:
        alphabet += "!@#$%^&*-_"
    return "".join(random.choice(alphabet) for _ in range(length))


def main() -> None:
    raw = input("Длина пароля (по умолчанию 12): ").strip()
    length = int(raw) if raw.isdigit() and int(raw) >= 4 else 12
    symbols_answer = input("Добавить спецсимволы? (д/н, по умолчанию д): ").strip().lower()
    use_symbols = symbols_answer != "н"

    print("Готовый пароль:", generate_password(length, use_symbols))


if __name__ == "__main__":
    main()
