from cinema_managment.halls import add_hall, show_halls
from cinema_managment.movies import add_movie, show_movies


def show_menu():
    print("\n=== Система управления кинотеатром ===")
    print("1. Добавить кинозал")
    print("2. Показать кинозалы")
    print("3. Добавить фильм")
    print("4. Показать фильмы")
    print("0. Выход")


def main():
    halls = []
    movies = []

    print("Добро пожаловать в Cinema Management System!")
    while True:
        show_menu()
        choice = input("Выберите пункт меню: ").strip()

        if choice == "1":
            add_hall(halls)
        elif choice == "2":
            show_halls(halls)
        elif choice == "3":
            add_movie(movies)
        elif choice == "4":
            show_movies(movies)
        elif choice == "0":
            print("Выход из программы.")
            break
        else:
            print("Ошибка: выберите пункт из списка.")


if __name__ == "__main__":
    main()