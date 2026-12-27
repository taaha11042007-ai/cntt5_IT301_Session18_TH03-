
"""Lịch suất chiếu trong ngày của CGV: xem theo nhiều tiêu chí bằng sorted và khóa tuple, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã, phim, giờ, phòng, ghế trống] theo thứ tự lên lịch."""
    return [["S01", "Lật Mặt 8", "19:30", 3, 42], ["S02", "Doraemon", "09:15", 1, 120],
            ["S03", "Lật Mặt 8", "09:15", 2, 42], ["S04", "Mai", "21:50", 1, 0],
            ["S05", "Doraemon", "14:00", 2, 80], ["S06", "Mai", "19:30", 1, 42]]


def check_criterion(text):
    """Tiêu chí "1" (giờ), "2" (ghế trống), "3" (phim); trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    criterion = str(text).strip()

    if criterion not in ("1", "2", "3"):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")

    return criterion


def sort_shows(shows, criterion):
    """List MỚI các suất xếp theo tiêu chí bằng sorted và khóa tuple."""
    criterion = check_criterion(criterion)

    if criterion == "1":
        return sorted(shows, key=lambda show: (show[2], show[3]))

    if criterion == "2":
        return sorted(shows, key=lambda show: (-show[4], show[2], show[3]))

    return sorted(shows, key=lambda show: (show[1], show[2]))


def find_show(shows, code):
    """Suất có mã code không phân biệt hoa thường; không có thì ValueError."""
    normalized_code = str(code).strip().upper()

    for show in shows:
        if show[0].upper() == normalized_code:
            return show

    raise ValueError(f"Không có suất {normalized_code}")


def book(shows, code, seats_text):
    """Đặt vé: trừ số ghế trống của suất; trả (mã, ghế còn lại)."""
    selected_show = find_show(shows, code)
    normalized_code = selected_show[0]
    available_seats = selected_show[4]

    if available_seats == 0:
        raise ValueError(f"Suất {normalized_code} đã hết vé")

    try:
        requested_seats = int(str(seats_text).strip())
    except (ValueError, TypeError):
        raise ValueError(f"Số vé phải từ 1 đến {available_seats}")

    if requested_seats < 1 or requested_seats > available_seats:
        raise ValueError(f"Số vé phải từ 1 đến {available_seats}")

    selected_show[4] -= requested_seats

    return normalized_code, selected_show[4]


def still_open(shows):
    """List MỚI các suất còn ghế trống, xếp như tiêu chí 1."""
    available_shows = [show for show in shows if show[4] > 0]

    return sort_shows(available_shows, "1")
