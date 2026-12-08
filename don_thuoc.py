"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái "MOI" vào cuối. Lỗi: "Mã đơn phải có dạng PC và 4 chữ số", "Số tiền phải là số nguyên dương"."""
    ma = code.strip().upper()
    if len(ma) != 6 or ma[0:2] != "PC":
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")
    for c in ma[2:6]:
        if c < "0" or c > "9":
            raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")
    s = amount_text.strip()
    if s == "":
        raise ValueError("Số tiền phải là số nguyên dương")
    for c in s:
        if c < "0" or c > "9":
            raise ValueError("Số tiền phải là số nguyên dương")
    tien = int(s)
    if tien <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    don = [ma, "MOI", tien]
    orders.append(don)
    return don


def cancel_order(orders, code):
    """Chuyển mọi đơn có mã code đang "MOI" sang "HUY", trả về số đơn đã hủy; không có đơn nào để hủy báo
    ValueError("Không có đơn <MÃ> đang chờ")."""
    ma = code.strip().upper()
    dem = 0
    for o in orders:
        if o[0] == ma and o[1] == "MOI":
            o[1] = "HUY"
            dem += 1
    if dem == 0:
        raise ValueError(f"Không có đơn {ma} đang chờ")
    return dem


def compact(orders):
    """Dồn các đơn "MOI" lên đầu, giữ nguyên thứ tự giữa chúng; các đơn "HUY" về cuối (thứ tự giữa chúng không quan trọng).
    Tại chỗ, một lượt. Trả về bộ (số đơn "MOI", số lần gán phần tử vào list)."""
    ghi = 0
    gan = 0
    for doc in range(len(orders)):  # duyệt 1 vòng O(n), bộ nhớ phụ O(1)
        if orders[doc][1] == "MOI":
            if ghi != doc:
                tam = orders[ghi]
                orders[ghi] = orders[doc]
                orders[doc] = tam
                gan += 2
            ghi += 1
    return ghi, gan


def drop_cancelled(orders):
    """Bỏ mọi đơn "HUY" khỏi danh sách (tại chỗ: dồn rồi cắt phần đuôi một lần), trả về số đơn đã bỏ."""
    ghi = 0
    for doc in range(len(orders)):  # dồn đơn MOI lên đầu O(n)
        if orders[doc][1] != "HUY":
            orders[ghi] = orders[doc]
            ghi += 1
    bo = len(orders) - ghi
    del orders[ghi:]
    return bo


def merge_duplicates(orders):
    """Gộp các đơn liền nhau có cùng mã (hệ thống gửi trùng): giữ đơn đầu tiên của mỗi nhóm liền nhau. Tại chỗ, một lượt.
    Trả về số đơn đã bỏ."""
    if len(orders) <= 1:
        return 0
    ghi = 1
    for doc in range(1, len(orders)):  # duyệt 1 vòng O(n)
        if orders[doc][0] != orders[ghi - 1][0]:
            orders[ghi] = orders[doc]
            ghi += 1
    bo = len(orders) - ghi
    del orders[ghi:]
    return bo


def reverse_in_place(orders):
    """Đảo ngược thứ tự danh sách tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa; không dùng reverse(), [::-1], reversed()."""
    l = 0
    r = len(orders) - 1
    while l < r:  # đổi chỗ hai đầu vào giữa O(n)
        tam = orders[l]
        orders[l] = orders[r]
        orders[r] = tam
        l += 1
        r -= 1
