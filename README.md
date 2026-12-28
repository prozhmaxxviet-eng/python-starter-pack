# Python Starter Pack

Краткая шпаргалка по базовому синтаксису Python 3 и 4 готовых мини-проекта для старта обучения (8+). Все скрипты работают на стандартной библиотеке - ничего доустанавливать не нужно.

## Как запустить

```bash
python3 projects/guess_number.py
```

*(На Windows вместо `python3` обычно используется `python`.)*

## Мини-проекты

| Файл | Что внутри |
|---|---|
| [`projects/guess_number.py`](./projects/guess_number.py) | Игра «Угадай число» с подсчетом попыток и проверкой ввода |
| [`projects/password_generator.py`](./projects/password_generator.py) | Консольный генератор паролей нужной длины |
| [`projects/mini_quiz.py`](./projects/mini_quiz.py) | Викторина из 5 вопросов по основам программирования |
| [`projects/todo_cli.py`](./projects/todo_cli.py) | Простой список задач в терминале (добавить, показать, удалить) |

## Короткая шпаргалка

```python
# Переменные и типы
name = "Алекс"
age = 12
is_online = True

# Условия
if age >= 12:
    print("Можно начинать с Python")
else:
    print("Отличный старт - Scratch или Roblox Studio")

# Цикл for
for step in range(1, 4):
    print(f"Шаг {step}")

# Списки и функции
def greet(student: str) -> str:
    return f"Привет, {student}!"

students = ["Анна", "Марк"]
for person in students:
    print(greet(person))
```
