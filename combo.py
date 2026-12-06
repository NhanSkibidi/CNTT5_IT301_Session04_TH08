"""Nghiệp vụ gợi ý combo trong ngân sách cho quán Cơm Tấm Phúc Lộc Thọ trên GrabFood.

Thực đơn là list các món [mã món, tên món, giá (đồng)]. Một combo là một tập các món khác nhau (mỗi món nhiều nhất một phần),
không rỗng, tổng giá không vượt ngân sách. Các hàm liệt kê, đếm combo viết bằng ĐỆ QUY.
"""
import timeit

SAMPLE_MENU = [
    ["CT01", "Cơm tấm sườn", 55000], ["CT02", "Cơm tấm sườn bì chả", 69000], ["CT03", "Canh khổ qua", 25000],
    ["CT04", "Trà đá", 5000], ["CT05", "Chả trứng thêm", 15000], ["CT06", "Nước sâm", 18000], ["CT07", "Sườn thêm", 30000],
]


def make_menu():
    """Có sẵn. Trả về bản sao thực đơn mẫu."""
    return [m[:] for m in SAMPLE_MENU]


def make_big_prices(n):
    """Có sẵn. Giá n món giả lập (đồng)."""
    return [5000 + (k * 7919) % 60 * 1000 for k in range(n)]


def money(amount):
    """Có sẵn. 99000 -> "99.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_budget(text):
    """Có sẵn. Ngân sách là số nguyên từ 10.000 đến 2.000.000; sai báo ValueError."""
    text = text.strip()
    if not text.isdigit() or not 10000 <= int(text) <= 2000000:
        raise ValueError("Ngân sách phải là số nguyên từ 10.000 đến 2.000.000")
    return int(text)


def count_combos_v1(prices, budget):
    """Giải pháp 1. Số combo (tập món không rỗng) có tổng giá <= budget; prices là list giá. Không làm đổi prices."""
    if budget < 0:
        return 0
    n = len(prices)

    def dfs(idx, total):
        if idx == n:
            return 1 if total <= budget else 0
        return dfs(idx + 1, total) + dfs(idx + 1, total + prices[idx])

    # Trừ 1 để bỏ combo rỗng (không chọn món nào)
    return dfs(0, 0) - 1


def count_combos_v2(prices, budget):
    """Giải pháp 2: cùng kết quả với giải pháp 1, cách làm khác, nhanh hơn rõ rệt khi ngân sách nhỏ so với thực đơn;
    40 món, ngân sách 200.000đ trong 1 giây. Không làm đổi prices."""
    if budget < 0 or not prices:
        return 0
    sorted_prices = sorted(prices)
    n = len(sorted_prices)
    suffix_sum = [0] * (n + 1)
    for idx in range(n - 1, -1, -1):
        suffix_sum[idx] = suffix_sum[idx + 1] + sorted_prices[idx]

    memo = {}

    def dfs(idx, rem):
        # Đã xét hết hoặc món rẻ nhất còn lại cũng vượt ngân sách còn lại
        if idx == n or rem < sorted_prices[idx]:
            return 1
        # Nếu tổng tất cả các món còn lại vẫn vừa rem thì mọi tập con đều hợp lệ
        if suffix_sum[idx] <= rem:
            return 1 << (n - idx)
        state = (idx, rem)
        if state in memo:
            return memo[state]
        res = dfs(idx + 1, rem) + dfs(idx + 1, rem - sorted_prices[idx])
        memo[state] = res
        return res

    # Trừ 1 để bỏ combo rỗng
    return dfs(0, budget) - 1


def best_combo(menu, budget):
    """Combo có tổng giá lớn nhất không vượt budget; nhiều combo cùng tổng thì chọn combo ít món hơn,
    vẫn bằng thì chọn combo có món đứng trước trong thực đơn (so lần lượt chỉ số món). Trả về list món theo thứ tự thực đơn,
    hoặc [] nếu không món nào vừa ngân sách. Đệ quy."""
    if budget <= 0 or not menu:
        return []
    n = len(menu)
    suffix_sum = [0] * (n + 1)
    for idx in range(n - 1, -1, -1):
        suffix_sum[idx] = suffix_sum[idx + 1] + menu[idx][2]

    best_sum = 0
    best_idxs = ()

    def is_better(cand_sum, cand_idxs):
        if cand_sum != best_sum:
            return cand_sum > best_sum
        if len(cand_idxs) != len(best_idxs):
            return len(cand_idxs) < len(best_idxs)
        return cand_idxs < best_idxs

    def dfs(idx, cur_sum, cur_idxs):
        nonlocal best_sum, best_idxs
        if cur_idxs and is_better(cur_sum, cur_idxs):
            best_sum = cur_sum
            best_idxs = cur_idxs
        if idx == n or cur_sum + suffix_sum[idx] < best_sum:
            return
        price = menu[idx][2]
        if cur_sum + price <= budget:
            dfs(idx + 1, cur_sum + price, cur_idxs + (idx,))
        dfs(idx + 1, cur_sum, cur_idxs)

    dfs(0, 0, ())
    return [menu[i] for i in best_idxs]


def benchmark(sizes, budget=150000, number=1):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    results = []
    for n in sizes:
        prices = make_big_prices(n)
        ms_v1 = timeit.timeit(lambda: count_combos_v1(prices, budget), number=number) * 1000 / number
        ms_v2 = timeit.timeit(lambda: count_combos_v2(prices, budget), number=number) * 1000 / number
        results.append((n, ms_v1, ms_v2))
    return results
