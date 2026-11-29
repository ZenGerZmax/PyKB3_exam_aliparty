def find_by_id(items, item_id):
    for item in items:
        if item["id"] == item_id:
            return item
    return None


def add_session(sessions, movies, halls):
    if not movies or not halls:
        print("Нельзя создать сеанс: нет фильмов или залов.")
        return

    print("Фильмы:")
    for movie in movies:
        print(f"{movie['id']}. {movie['title']}")
    print("Залы:")
    for hall in halls:
        print(f"{hall['id']}. {hall['name']}")

    try:
        movie_id = int(input("ID фильма: "))
        hall_id = int(input("ID зала: "))
    except ValueError:
        print("ID должен быть числом.")
        return

    if find_by_id(movies, movie_id) is None:
        print("Фильм с таким ID не найден.")
        return
    if find_by_id(halls, hall_id) is None:
        print("Зал с таким ID не найден.")
        return

    date = input("Дата: ").strip()
    time = input("Время: ").strip()
    if not date or not time:
        print("Дата и время не должны быть пустыми.")
        return

    session_id = max((s["id"] for s in sessions), default=0) + 1
    sessions.append({
        "id": session_id,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "date": date,
        "time": time,
    })
    print(f"Сеанс {session_id} создан.")


def show_sessions(sessions, movies, halls):
    if not sessions:
        print("Сеансов нет.")
        return

    for s in sessions:
        movie = find_by_id(movies, s["movie_id"])
        hall = find_by_id(halls, s["hall_id"])
        print(f"{s['id']}. {movie['title']} | {hall['name']} | {s['date']} {s['time']}")