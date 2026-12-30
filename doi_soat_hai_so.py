"""Đối soát hóa đơn gộp với hai sổ đã xếp trên iVIVU: hai con trỏ đi trên hai list, bảng băm để so sánh."""


def match_brute(rooms, extras, invoice):
    """Vét cạn để đối chiếu: trả (i, j) đầu tiên với rooms[i] + extras[j] == invoice, hoặc None."""
    for i, room_fee in enumerate(rooms):
        for j, extra_fee in enumerate(extras):
            if room_fee + extra_fee == invoice:
                return i, j
    return None


def match_two_pointers(rooms, extras, invoice):
    """Hai list đã xếp tăng dần: i đi từ đầu rooms, j đi từ cuối extras; trả ((i, j), số bước) hoặc (None, số bước)."""
    i = 0
    j = len(extras) - 1
    steps = 0
    while i < len(rooms) and j >= 0:
        steps += 1
        total = rooms[i] + extras[j]
        if total == invoice:
            return (i, j), steps
        # Tổng quá nhỏ thì loại rooms[i], quá lớn thì loại extras[j]
        if total < invoice:
            i += 1
        else:
            j -= 1
    return None, steps


def match_hash(rooms, extras, invoice):
    """Không cần hai sổ đã xếp: ghi mọi khoản của extras vào từ điển (giá trị -> vị trí đầu tiên), rồi duyệt rooms một lượt; trả (i, j) hoặc None."""
    extra_index = {}
    for j, extra_fee in enumerate(extras):
        if extra_fee not in extra_index:
            extra_index[extra_fee] = j
    for i, room_fee in enumerate(rooms):
        needed = invoice - room_fee
        if needed in extra_index:
            return i, extra_index[needed]
    return None


def match_line(rooms, extras, invoice):
    """Dòng đối soát dùng kết quả của hai con trỏ: "Hóa đơn 1080: tiền phòng 700 + phụ thu 380, 5 bước" hoặc "Hóa đơn 2000: không khớp, 6 bước"."""
    pair, steps = match_two_pointers(rooms, extras, invoice)
    if pair is None:
        return f"Hóa đơn {invoice}: không khớp, {steps} bước"
    i, j = pair
    return f"Hóa đơn {invoice}: tiền phòng {rooms[i]} + phụ thu {extras[j]}, {steps} bước"


if __name__ == "__main__":
    rooms = [300, 450, 450, 700, 900, 1200]
    extras = [50, 120, 200, 380, 500]
    for invoice in [1080, 500, 900, 2000, 100]:
        print(match_line(rooms, extras, invoice))
    print(match_brute(rooms, extras, 900), match_hash(rooms, extras, 900))
    print(match_line([400], [400], 800), "|", match_line([], extras, 500), "|", match_line(rooms, [], 500))
