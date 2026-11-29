def find_by_id(items, item_id):
    """Вернуть элемент списка с нужным id или None."""
    for item in items:
        if item.get("id") == item_id:
            return item
    return None


def read_int(prompt):
    """Запросить целое число. Если ввод не число — вернуть None."""
    value = input(prompt).strip()
    try:
        return int(value)
    except ValueError:
        return None


def get_hall_size(hall):
    """Вернуть (количество рядов, количество мест в ряду) для зала."""
    return hall["rows"], hall["seats_per_row"]


def format_session(session):
    """Короткое текстовое описание сеанса: все его поля через запятую."""
    return ", ".join(f"{key}: {value}" for key, value in session.items())


def is_seat_taken(bookings, session_id, row, seat):
    """Проверить, занято ли место на сеансе."""
    for booking in bookings:
        if (
            booking["session_id"] == session_id
            and booking["row"] == row
            and booking["seat"] == seat
        ):
            return True
    return False


def next_booking_id(bookings):
    """Следующий свободный id (не повторяется даже после отмены броней)."""
    if not bookings:
        return 1
    return max(booking["id"] for booking in bookings) + 1

def add_booking(bookings, sessions, halls):
    """Создать бронирование. Возвращает новую бронь или None при ошибке."""
    if not sessions:
        print("Ошибка: сеансов нет, бронировать нельзя.")
        return None

def show_bookings(bookings, sessions):
    """Вывести все бронирования вместе с информацией о сеансе."""
    if not bookings:
        print("Бронирований пока нет.")
        return

def cancel_booking(bookings):
    """Запросить ID бронирования и удалить его, если оно существует."""
    booking_id = read_int("ID бронирования для отмены: ")
    booking = find_by_id(bookings, booking_id) if booking_id is not None else None
    if booking is None:
        print("Ошибка: бронирования с таким ID не существует.")
        return False