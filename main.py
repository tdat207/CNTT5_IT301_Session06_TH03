"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity. Chạy: python main.py"""
from don_thuoc import make_orders, money, add_order, cancel_order, drop_cancelled, merge_duplicates, reverse_in_place


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: "<i>. <mã> | <trạng thái> | <tiền>" từng đơn, rồi "Tổng: <n> đơn"; rỗng in "Chưa có đơn nào."."""
    if len(orders) == 0:
        print("Chưa có đơn nào.")
        return
    for i in range(len(orders)):
        o = orders[i]
        print(f"{i + 1}. {o[0]} | {o[1]} | {money(o[2])}")
    print(f"Tổng: {len(orders)} đơn")


def clean_menu(orders):
    """Chức năng 4, menu phụ: 1 bỏ đơn hủy, 2 gộp đơn trùng liền nhau, 3 đảo thứ tự (mới nhất lên đầu)."""
    print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
    chon = input("Chọn thao tác: ").strip()
    if chon == "1":
        k = drop_cancelled(orders)
        print(f"Đã bỏ {k} đơn hủy. Còn {len(orders)} đơn.")
    elif chon == "2":
        k = merge_duplicates(orders)
        print(f"Đã gộp {k} đơn trùng. Còn {len(orders)} đơn.")
    elif chon == "3":
        reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    orders = make_orders()
    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()
        if chon == "1":
            show_orders(orders)
        elif chon == "2":
            ma = input("Mã đơn: ")
            tien = input("Số tiền (đồng): ")
            try:
                don = add_order(orders, ma, tien)
                print(f"Đã nhận {don[0]}.")
            except ValueError as e:
                print("Lỗi:", e)
        elif chon == "3":
            ma = input("Mã đơn: ")
            try:
                k = cancel_order(orders, ma)
                print(f"Đã hủy {k} đơn.")
            except ValueError as e:
                print("Lỗi:", e)
        elif chon == "4":
            clean_menu(orders)
        elif chon == "5":
            print("Đã chốt danh sách đơn. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
