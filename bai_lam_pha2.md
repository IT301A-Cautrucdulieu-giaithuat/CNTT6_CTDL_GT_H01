# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 07
- **Họ tên:Vũ Đình Anh Tuấn**
- **Lớp:CNTT6**
- **Link repository:https://github.com/IT301A-Cautrucdulieu-giaithuat/CNTT6_CTDL_GT_H01**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):Gemini**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**

## 4.6. Cặp đôi rời hàng chờ

> Chấm trực tiếp trên file snapstudio/hang_doi.py (phương thức roi_hang).

- [ ] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file snapstudio/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed in 0.02s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("DC-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có DC-111, cặp đôi đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng DC-111, DC-222, DC-333; cặp đôi cuối rời hàng, sau đó thêm DC-444
   roi_hang trả True; to_list() = ['DC-111', 'DC-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm DC-444: to_list() = ['DC-111', 'DC-222', 'DC-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng DC-111, DC-222; gọi roi_hang("DC-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['DC-111', 'DC-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | |
| TH2. Hàng chỉ có 1 cặp đôi, cặp đôi đó rời hàng | Đúng | |
| TH3. Cặp đôi cuối rời hàng, sau đó thêm 1 cặp đôi mới | Đúng | |
| TH4. Mã đơn chụp không có trong hàng | Đúng | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Trong trường hợp xấu nhất (node nằm cuối hàng hoặc không tồn tại), vòng lặp phải duyệt qua toàn bộ n phần tử từ head. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ thực hiện một số phép gán lại con trỏ cố định (prev.next = curr.next, cập nhật head/tail, giảm _size) mà không cần duyệt thêm. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, độ phức tạp tổng thể vẫn là O(n) vì hàm truyền vào giá trị value chứ không phải tham chiếu node, nên dù việc gỡ node tốn O(1) thì thuật toán vẫn bắt buộc phải duyệt tuần tự từ đầu danh sách để tìm node chứa value mất O(n).