"""Chương trình menu dòng lệnh gợi ý combo GrabFood. Chạy: python main.py"""
from combo import make_menu, money, parse_budget, count_combos_v1, count_combos_v2, best_combo, benchmark

SIZES = (16, 18, 20)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GRABFOOD - CƠM TẤM PHÚC LỘC THỌ =====")
    print("1. Xem thực đơn")
    print("2. Gợi ý combo sát ngân sách")
    print("3. Đếm số combo trong ngân sách")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    menu = make_menu()
    prices = [item[2] for item in menu]
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            for item in menu:
                print(f"{item[0]} | {item[1]} | {money(item[2])}")
        elif choice == "2":
            budget_text = input("Ngân sách (đồng): ")
            try:
                budget = parse_budget(budget_text)
            except ValueError as err:
                print(f"Lỗi: {err}")
                continue
            chosen = best_combo(menu, budget)
            if not chosen:
                print("Không có món nào vừa ngân sách.")
            else:
                total = sum(item[2] for item in chosen)
                names = ", ".join(item[1] for item in chosen)
                print(f"Combo {money(total)} ({len(chosen)} món): {names}")
        elif choice == "3":
            print("1. Giải pháp 1  2. Giải pháp 2")
            sub_choice = input("Chọn giải pháp: ").strip()
            if sub_choice not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue
            budget_text = input("Ngân sách (đồng): ")
            try:
                budget = parse_budget(budget_text)
            except ValueError as err:
                print(f"Lỗi: {err}")
                continue
            count = count_combos_v1(prices, budget) if sub_choice == "1" else count_combos_v2(prices, budget)
            print(f"Có {count} combo trong {money(budget)}.")
        elif choice == "4":
            rows = benchmark(SIZES)
            print("số món | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, ms_v1, ms_v2 in rows:
                print(f"{n} | {ms_v1:.1f} | {ms_v2:.2f}")
        elif choice == "5":
            print("Chúc ngon miệng!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
