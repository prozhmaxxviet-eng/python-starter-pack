import random


def play() -> None:
    secret = random.randint(1, 100)
    attempts = 0
    print("Я загадал число от 1 до 100. Попробуй угадать!")

    while True:
        raw = input("Твое число (или 'выход'): ").strip().lower()
        if raw == "выход":
            print(f"Игра завершена. Было загадано число {secret}.")
            break

        if not raw.isdigit():
            print("Введи целое число от 1 до 100.")
            continue

        guess = int(raw)
        attempts += 1

        if guess < secret:
            print("Больше!")
        elif guess > secret:
            print("Меньше!")
        else:
            print(f"Верно! Ты угадал за {attempts} попыт.")
            break


if __name__ == "__main__":
    play()
