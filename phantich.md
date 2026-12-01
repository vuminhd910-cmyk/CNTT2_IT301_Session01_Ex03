# Phân tích và thiết kế giải pháp thống kê khung giờ đặt hàng

## 1. Phân tích Input / Output & Edge Cases

### A. `parse_hour(text)`
* **Input:** `text` (chuỗi thời gian, có thể có khoảng trắng thừa hoặc dữ liệu lỗi).
* **Output thường:** Số nguyên `int` trong khoảng `0` đến `23` (ví dụ: `"20:15"` trả về `20`).
* **Các trường hợp bẫy (Edge Cases):**
  * **Bẫy 1 (Thừa khoảng trắng):** `" 09:05 "` $\rightarrow$ cắt khoảng trắng hai đầu thành `"09:05"`, hợp lệ $\rightarrow$ trả về `9`.
  * **Bẫy 2 (Sai định dạng / ngoài khoảng):** `"24:10"`, `"07:60"`, `"9:05"`, `"ab:cd"`, `""` $\rightarrow$ không hợp lệ $\rightarrow$ trả về `None`.
  * **Bẫy 3, 4, 5:** Không áp dụng trực tiếp trên một chuỗi giờ đơn lẻ.

### B. `count_by_hour(times)`
* **Input:** `times` (danh sách/iterable các chuỗi thời gian dạng `"HH:MM"`).
* **Output thường:** Tuple `(counts, invalid_count)`, trong đó `counts` là list gồm `24` số nguyên (`int`, chỉ số `0` đến `23`) và `invalid_count` là số nguyên (`int`) đếm số dòng không hợp lệ.
* **Các trường hợp bẫy:**
  * **Bẫy 1:** `" 09:05 "` được tính `+1` vào `counts[9]`.
  * **Bẫy 2:** Các dòng sai định dạng/ngoài khoảng tăng `invalid_count` thêm `1` mỗi dòng, không làm dừng chương trình.
  * **Bẫy 3 & 4:** Chỉ cộng dồn vào ô giờ tương ứng; việc chọn khung giờ sớm hơn khi bằng nhau và định dạng hiển thị do tầng thông báo xử lý.
  * **Bẫy 5 (Rỗng hoặc toàn lỗi):** Trả về `([0] * 24, invalid_count)`.

### C. `peak_hour_message(times)`
* **Input:** `times` (danh sách/iterable các chuỗi thời gian).
* **Output thường:** Chuỗi `str` dạng `Giờ cao điểm: HH:00 - HH:59 (X đơn). Bỏ qua Y dòng lỗi.`.
* **Các trường hợp bẫy:**
  * **Bẫy 1:** `" 09:05 "` được tính vào giờ `09`.
  * **Bẫy 2:** Số dòng lỗi được ghi nhận vào phần `Bỏ qua Y dòng lỗi.`.
  * **Bẫy 3 (Hai khung giờ bằng nhau):** Với `["13:10", "08:00", "13:55", "08:30"]`, cả giờ `8` và giờ `13` đều có `2` đơn $\rightarrow$ chọn giờ sớm hơn là `8` $\rightarrow$ `Giờ cao điểm: 08:00 - 08:59 (2 đơn). Bỏ qua 0 dòng lỗi.`.
  * **Bẫy 4 (Giờ một chữ số):** Giờ `0` hiển thị `00:00 - 00:59`, giờ `8` hiển thị `08:00 - 08:59`.
  * **Bẫy 5 (Không có đơn hợp lệ):** Trả về `Chưa có đơn hàng hợp lệ. Bỏ qua Y dòng lỗi.`.

---

## 2. Thiết kế giải pháp và 24 ô đếm

* **Vì sao 24 ô đếm là đủ?** Bài toán chỉ cần tổng hợp số đơn theo từng khung giờ tròn (`0` đến `23`) để tìm giờ cao điểm, không cần lưu trữ từng đơn hay chi tiết phút sau khi phân loại. Mỗi lần đọc một dòng hợp lệ có giờ `h`, chỉ cần tăng `counts[h]` thêm `1`. Sau khi duyệt xong, mảng 24 ô đã đủ dữ liệu cho mọi khung giờ trong ngày.
* **Các ô khác 0 sau kịch bản chạy thử đầu tiên** (giả sử danh sách gồm `["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "20:05", "07:60", "9:05"]`):
  * Ô `9`: `1`
  * Ô `13`: `1`
  * Ô `20`: `3`
  * Ô `21`: `1`
  * Các ô còn lại (`0` đến `23`): `0`.

---

## 3. Thứ tự kiểm tra trong `parse_hour(text)`

1. Kiểm tra `isinstance(text, str)`; nếu không phải chuỗi thì trả về `None`.
2. Loại bỏ khoảng trắng hai đầu: `s = text.strip()`.
3. Kiểm tra độ dài chuỗi phải đúng bằng `5`: `if len(s) != 5: return None`.
4. Kiểm tra ký tự ở vị trí thứ `2` phải là dấu `":"`: `if s[2] != ":": return None`.
5. Tách phần giờ `hh_str = s[:2]` và phần phút `mm_str = s[3:]`.
6. Kiểm tra cả `hh_str` và `mm_str` đều chỉ chứa chữ số (`hh_str.isdigit() and mm_str.isdigit()`).
7. Ép kiểu số nguyên `hour = int(hh_str)`, `minute = int(mm_str)` và kiểm tra miền giá trị `0 <= hour <= 23` và `0 <= minute <= 59`. Nếu đạt thì trả về `hour`, ngược lại trả về `None`.

**Vì sao phải kiểm tra độ dài và dấu `":"` trước khi gọi `int()`?**
* Tránh lỗi `ValueError` hoặc nhận nhầm các chuỗi có dấu `+`/`-` (ví dụ `"+1:05"` hoặc `"-1:05"` vẫn ép được sang `int` nếu không lọc trước).
* Đảm bảo chuỗi có đúng cấu trúc 5 ký tự và dấu phân cách ở vị trí `2` trước khi cắt lát và chuyển đổi số.

---

## 4. Mã giả cho `peak_hour_message(times)`

```text
HAM peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)

    best_hour = -1
    max_orders = 0

    VOI hour TU 0 DEN 23:
        # Dùng '>' thay vì '>=' để giữ giờ nhỏ hơn (sớm hơn) khi số đơn bằng nhau
        NEU counts[hour] > max_orders:
            max_orders = counts[hour]
            best_hour = hour

    NEU max_orders == 0 HOAC best_hour == -1:
        TRA VE "Chưa có đơn hàng hợp lệ. Bỏ qua " + invalid_count + " dòng lỗi."

    slot = dinh_dang_2_chu_so(best_hour) + ":00 - " + dinh_dang_2_chu_so(best_hour) + ":59"
    TRA VE "Giờ cao điểm: " + slot + " (" + max_orders + " đơn). Bỏ qua " + invalid_count + " dòng lỗi."
```

---

## 5. Mở rộng tìm khung giờ vắng nhất (trong các giờ có ít nhất một đơn)

* **Cần thêm vào thiết kế:** Trong vòng lặp duyệt `hour` từ `0` đến `23`, bổ sung theo dõi `min_orders` (khởi tạo `None`) và `quietest_hour = -1`. Khi `counts[hour] > 0`, nếu `min_orders is None` hoặc `counts[hour] < min_orders` (dùng `<` nghiêm ngặt để ưu tiên giờ sớm hơn khi bằng nhau), cập nhật `min_orders = counts[hour]` và `quietest_hour = hour`.
* **Độ phức tạp có thay đổi không?** Không thay đổi. Vòng lặp vẫn chỉ quét cố định `24` khung giờ, nên độ phức tạp thời gian và bộ nhớ phụ theo số đơn $n$ vẫn giữ nguyên.

---

## 6. Độ phức tạp thuật toán (theo $n$ là số dòng)

| Hàm | Thời gian (Time) | Bộ nhớ phụ (Auxiliary Space) |
| :--- | :--- | :--- |
| `parse_hour(text)` | $O(1)$ | $O(1)$ |
| `count_by_hour(times)` | $O(n)$ | $O(1)$ |
| `peak_hour_message(times)` | $O(n)$ | $O(1)$ |

**So với cách lưu tất cả các giờ vào một list rồi sắp xếp:**
* **Bộ nhớ:** Lưu toàn bộ giờ vào list tốn $O(n)$ bộ nhớ phụ (tăng theo số đơn), còn dùng 24 ô đếm chỉ tốn $O(1)$ (cố định 24 số nguyên).
* **Thời gian:** Sắp xếp tốn $O(n \log n)$, trong khi dùng 24 ô đếm chỉ tốn $O(n)$ nhờ duyệt một lần và xét cố định 24 ô. 