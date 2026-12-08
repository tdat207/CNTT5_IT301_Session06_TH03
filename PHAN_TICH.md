# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | không nhập | danh sách các đơn kèm tổng số đơn | danh sách rỗng in Chưa có đơn nào. |
| 2 | mã đơn, số tiền (str) | Đã nhận MÃ. | sai mã báo Lỗi: Mã đơn phải có dạng PC và 4 chữ số, sai tiền báo Lỗi: Số tiền phải là số nguyên dương |
| 3 | mã đơn (str) | Đã hủy k đơn. | không có đơn đang chờ báo Lỗi: Không có đơn MÃ đang chờ |
| 4 (3 cách dọn) | chọn 1, 2 hoặc 3 (str) | báo số đơn đã bỏ/gộp và số đơn còn lại, hoặc báo đã đảo thứ tự | chọn sai báo Lựa chọn không hợp lệ. |
| Menu | số 1-5 (str) | chạy đúng mục đã chọn, bấm 5 để thoát | nhập sai báo Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

Vào chương trình sẽ tạo sẵn 9 đơn mẫu, rồi lặp menu 1 đến 5. Chọn chức năng nào thì gọi hàm làm chức năng đó, nhập sai thì báo lỗi rồi quay lại menu chứ không tắt chương trình, bấm 5 thì thoát.

## 3. Chạy tay compact

Với 9 đơn mẫu (PC1001, PC1002[HUY], PC1003, PC1003, PC1004[HUY], PC1005, PC1005, PC1005, PC1006):

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| 0 (PC1001, MOI) | 0 -> 1 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 0 |
| 1 (PC1002, HUY) | 1 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 0 |
| 2 (PC1003, MOI) | 1 -> 2 | PC1001, PC1003, PC1002, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 2 |
| 3 (PC1003, MOI) | 2 -> 3 | PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006 | 2 |
| 4 (PC1004, HUY) | 3 | PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006 | 2 |
| 5 (PC1005, MOI) | 3 -> 4 | PC1001, PC1003, PC1003, PC1005, PC1004, PC1002, PC1005, PC1005, PC1006 | 4 |
| 6 (PC1005, MOI) | 4 -> 5 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1002, PC1004, PC1005, PC1006 | 6 |
| 7 (PC1005, MOI) | 5 -> 6 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1004, PC1002, PC1006 | 8 |
| 8 (PC1006, MOI) | 6 -> 7 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004 | 10 |

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| remove trong vòng lặp | mỗi lần xóa 1 đơn ở giữa/đầu phải dịch gần hết các đơn phía sau | O(n^2) |
| Dồn tại chỗ | mỗi đơn giữ lại chỉ chép đúng 1 lần | O(n) |

Lệnh `del orders[k:]` ở cuối chỉ chạy đúng 1 lần sau khi vòng lặp kết thúc, cắt bỏ phần đuôi thừa mất tối đa O(n) nên tổng thời gian vẫn giữ nguyên O(n).
