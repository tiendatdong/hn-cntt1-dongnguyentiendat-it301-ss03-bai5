import re
import timeit
import sys


SAMPLE_LOGS = [
    ["VT1024", 470],
    ["VT1024", 485],
    ["VT2000", 510],
    ["VT3000", 535],
    ["VT2000", 550],
    ["VT1024", 720],
    ["VT3001", 725],
    ["VT4096", 810]
]


def make_logs():
    return [log.copy() for log in SAMPLE_LOGS]


def make_big_logs(n):
    logs = []

    for i in range(n):
        card_id = f"VT{i % 5000:04d}"
        minute = i % 1440
        logs.append([card_id, minute])

    return logs


def validate_card_id(card_id):
    if not isinstance(card_id, str):
        return False

    return re.fullmatch(r"VT\d{4}", card_id.strip().upper()) is not None


def validate_time(time_text):
    if not isinstance(time_text, str):
        return False, "Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"

    if not re.fullmatch(r"\d{2}:\d{2}", time_text.strip()):
        return False, "Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"

    hour, minute = map(int, time_text.strip().split(":"))

    if hour > 23 or minute > 59:
        return False, "Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"

    return True, hour * 60 + minute


def format_time(total_minutes):
    hour = total_minutes // 60
    minute = total_minutes % 60

    return f"{hour:02d}:{minute:02d}"


def validate_positive_integer(value):
    try:
        number = int(value)

        if number <= 0 or str(number) != str(value).strip():
            return False

        return True, number

    except (ValueError, TypeError):
        return False


def get_recent_logs(logs, k):
    valid, result = validate_positive_integer(k)

    if not valid:
        return False, "Lỗi: Số lượt phải là số nguyên dương"

    return True, logs[-result:][::-1]


def add_log(logs, card_id, time_text):
    if not validate_card_id(card_id):
        return False, "Lỗi: Mã thẻ phải gồm VT và 4 chữ số"

    card_id = card_id.strip().upper()

    valid, result = validate_time(time_text)

    if not valid:
        return False, result

    if logs and result < logs[-1][1]:
        previous_time = format_time(logs[-1][1])
        return False, (
            f"Lỗi: Giờ quẹt không được sớm hơn lượt trước "
            f"({previous_time})"
        )

    logs.append([card_id, result])

    return True, f"Đã ghi lượt quẹt {card_id} lúc {format_time(result)}."


def count_card_logs(logs, card_id):
    if not validate_card_id(card_id):
        return False, "Lỗi: Mã thẻ phải gồm VT và 4 chữ số"

    card_id = card_id.strip().upper()
    count = 0

    for log in logs:
        if log[0] == card_id:
            count += 1

    return True, count


def busiest_hour(logs):
    if not logs:
        return None, 0

    hour_counts = [0] * 24

    for log in logs:
        hour = log[1] // 60
        hour_counts[hour] += 1

    best_hour = 0
    best_count = hour_counts[0]

    for hour in range(1, 24):
        if hour_counts[hour] > best_count:
            best_hour = hour
            best_count = hour_counts[hour]

    return best_hour, best_count


def benchmark():
    sizes = [20000, 40000, 80000]
    results = []

    for size in sizes:
        logs = make_big_logs(size)
        card_id = "VT1024"

        count_time = timeit.timeit(
            lambda: count_card_logs(logs, card_id),
            number=5
        ) / 5 * 1000

        busy_time = timeit.timeit(
            lambda: busiest_hour(logs),
            number=5
        ) / 5 * 1000

        results.append((size, count_time, busy_time))

    return results