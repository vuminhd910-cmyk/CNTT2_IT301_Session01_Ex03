def parse_hour(text):
    if not isinstance(text, str):
        return None

    s = text.strip()
    if len(s) != 5 or s[2] != ":":
        return None

    hh_str, mm_str = s[:2], s[3:]
    if not (hh_str.isdigit() and mm_str.isdigit()):
        return None

    hour = int(hh_str)
    minute = int(mm_str)

    if 0 <= hour <= 23 and 0 <= minute <= 59:
        return hour
    return None


def count_by_hour(times):
    counts = [0] * 24
    invalid_count = 0

    for item in times:
        hour = parse_hour(item)
        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1

    return counts, invalid_count


def peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)

    best_hour = -1
    max_orders = 0

    for hour in range(24):
        if counts[hour] > max_orders:
            max_orders = counts[hour]
            best_hour = hour

    if max_orders == 0 or best_hour == -1:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."

    slot = f"{best_hour:02d}:00 - {best_hour:02d}:59"
    return f"Giờ cao điểm: {slot} ({max_orders} đơn). Bỏ qua {invalid_count} dòng lỗi."


if __name__ == "__main__":
    sample_times = [
        "20:15",
        " 09:05 ",
        "20:47",
        "13:30",
        "24:10",
        "21:02",
        "20:05",
        "07:60",
        "9:05",
    ]
    counts_sample, err_sample = count_by_hour(sample_times)

    print(f'parse_hour(" 09:05 "): {parse_hour(" 09:05 ")} | parse_hour("24:10"): {parse_hour("24:10")}')
    print(f"Số đơn lúc 20 giờ: {counts_sample[20]} | số dòng lỗi: {err_sample}")
    print(peak_hour_message(sample_times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "00:50", "12:00", "12:30"]))
    print(peak_hour_message(["24:10", "07:60"]))
    print(peak_hour_message([])) 