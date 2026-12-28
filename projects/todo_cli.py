def show_menu() -> None:
    print("\n1. Показать задачи")
    print("2. Добавить задачу")
    print("3. Удалить задачу")
    print("4. Выход")


def main() -> None:
    tasks: list[str] = []

    while True:
        show_menu()
        choice = input("Выбери пункт: ").strip()

        if choice == "1":
            if not tasks:
                print("Список пока пуст.")
            else:
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task}")
        elif choice == "2":
            text = input("Новая задача: ").strip()
            if text:
                tasks.append(text)
                print("Добавлено.")
        elif choice == "3":
            raw = input("Номер задачи для удаления: ").strip()
            if raw.isdigit():
                idx = int(raw) - 1
                if 0 <= idx < len(tasks):
                    removed = tasks.pop(idx)
                    print(f"Удалено: {removed}")
                else:
                    print("Нет задачи с таким номером.")
            else:
                print("Нужно ввести номер.")
        elif choice == "4":
            print("Пока!")
            break
        else:
            print("Выбери цифру от 1 до 4.")


if __name__ == "__main__":
    main()
