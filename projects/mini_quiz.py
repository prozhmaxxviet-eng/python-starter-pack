QUESTIONS = [
    ("Какая функция выводит текст в консоль в Python?", "print"),
    ("Какой тип данных хранит True или False?", "bool"),
    ("С какого индекса начинается список в Python?", "0"),
    ("Каким ключевым словом объявляют функцию?", "def"),
    ("Какой символ начинает однострочный комментарий?", "#"),
]


def run_quiz() -> None:
    score = 0
    print("Мини-викторина по Python (5 вопросов)\n")

    for index, (question, correct) in enumerate(QUESTIONS, start=1):
        answer = input(f"{index}. {question}\n> ").strip().lower()
        if answer == correct:
            print("Верно!\n")
            score += 1
        else:
            print(f"Не совсем. Правильный ответ: {correct}\n")

    print(f"Итог: {score} из {len(QUESTIONS)}")


if __name__ == "__main__":
    run_quiz()
