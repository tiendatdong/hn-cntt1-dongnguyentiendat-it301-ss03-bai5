import sys

from quet_the import (
    make_logs,
    get_recent_logs,
    add_log,
    count_card_logs,
    busiest_hour,
    format_time,
    benchmark
)


def show_menu():
    print("\n===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def handle_recent_logs(logs):
    if not logs:
        print("Nhật ký hiện đang trống.")
        return

    k = input("Số lượt cần xem: ")

    success, result = get_recent_logs(logs, k)

    if not success:
        print(result)
        return

    for index, log in enumerate(result, 1):
        print(
            f"{index}. {format_time(log[1])} | {log[0]}"
        )


def handle_add_log(logs):
    card_id = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")

    success, message = add_log(logs, card_id, time_text)

    print(message)


def handle_lookup(logs):
    if not logs:
        print("Nhật ký hiện đang trống.")
        return

    print("1. Số lượt của một thẻ  2. Giờ đông nhất")

    choice = input("Chọn tra cứu: ").strip()

    if choice == "1":
        card_id = input("Mã thẻ: ")

        success, result = count_card_logs(logs, card_id)

        if success:
            print(
                f"Thẻ {card_id.strip().upper()} quẹt "
                f"{result} lượt."
            )
        else:
            print(result)

    elif choice == "2":
        hour, count = busiest_hour(logs)

        print(
            f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 "
            f"với {count} lượt."
        )

    else:
        print("Lựa chọn không hợp lệ.")


def handle_benchmark():
    print("\nPHIÊN BẢN PYTHON:", sys.version.split()[0])
    print("\nBẢNG ĐO HIỆU NĂNG")
    print("n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms)")

    results = benchmark()

    previous_count = None
    previous_busy = None

    for size, count_time, busy_time in results:
        if previous_count is None:
            print(
                f"{size} | {count_time:.3f} | {busy_time:.3f}"
            )
        else:
            count_ratio = (
                count_time / previous_count
                if previous_count else 0
            )

            busy_ratio = (
                busy_time / previous_busy
                if previous_busy else 0
            )

            print(
                f"{size} | {count_time:.3f} (x{count_ratio:.1f}) "
                f"| {busy_time:.3f} (x{busy_ratio:.1f})"
            )

        previous_count = count_time
        previous_busy = busy_time


def main():
    logs = make_logs()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_recent_logs(logs)

        elif choice == "2":
            handle_add_log(logs)

        elif choice == "3":
            handle_lookup(logs)

        elif choice == "4":
            handle_benchmark()

        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()