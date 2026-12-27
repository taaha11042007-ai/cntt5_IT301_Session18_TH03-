
# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lịch theo tiêu chí 1 | Chuỗi `"1"` | Danh sách giờ tăng dần, cùng giờ phòng tăng dần | `Lỗi: Tiêu chí phải là 1, 2 hoặc 3` nếu nhập sai |
| Xem lịch theo tiêu chí 2 | Chuỗi `"2"` | Ghế trống giảm dần, cùng số ghế thì giờ tăng dần, rồi phòng tăng dần | `Lỗi: Tiêu chí phải là 1, 2 hoặc 3` nếu nhập sai |
| Xem lịch theo tiêu chí 3 | Chuỗi `"3"` | Tên phim A-Z, cùng phim thì giờ tăng dần | `Lỗi: Tiêu chí phải là 1, 2 hoặc 3` nếu nhập sai |
| Đặt vé | Mã suất và số vé dạng chuỗi | Cập nhật ghế trống, trả mã suất và số ghế còn lại | Không có suất, suất hết vé, số vé không hợp lệ |
| Xem suất còn vé | Lựa chọn menu `"3"` | Danh sách suất có ghế trống, xếp theo giờ tăng dần | Không hiển thị suất đã hết vé |
| Thoát | Lựa chọn menu `"4"` | In `Tạm biệt!` và kết thúc chương trình | Lựa chọn menu ngoài 1-4 sẽ báo không hợp lệ |

### Các trường hợp đặt vé

| Trường hợp | Input | Kết quả |
|---|---|---|
| Đặt vé hợp lệ | `S02`, `20` | `Đã đặt vé suất S02, còn 100 ghế` |
| Mã viết thường | `s02`, `20` | Xử lý như mã `S02` |
| Mã không tồn tại | `S09`, `1` | `Lỗi: Không có suất S09` |
| Suất đã hết vé | `S04`, `1` | `Lỗi: Suất S04 đã hết vé` |
| Số vé bằng 0 | `S01`, `0` | `Lỗi: Số vé phải từ 1 đến 42` |
| Số vé vượt số ghế | `S01`, `43` | `Lỗi: Số vé phải từ 1 đến 42` |
| Số vé âm | `S01`, `-1` | `Lỗi: Số vé phải từ 1 đến 42` |
| Số vé thập phân | `S01`, `2.5` | `Lỗi: Số vé phải từ 1 đến 42` |
| Số vé rỗng | `S01`, chuỗi rỗng | `Lỗi: Số vé phải từ 1 đến 42` |

## 2. Luồng chương trình

1. Gọi `make_shows()` để tạo danh sách suất chiếu ban đầu.
2. Hiển thị menu chính.
3. Nhận lựa chọn từ người dùng.
4. Nếu chọn 1:
   - Hiển thị menu ba tiêu chí.
   - Nhận tiêu chí.
   - Gọi `sort_shows()`.
   - Nếu hợp lệ, in danh sách đã sắp xếp.
   - Nếu sai, in thông báo lỗi và quay lại menu chính.
5. Nếu chọn 2:
   - Nhập mã suất và số vé.
   - Gọi `book()` để tìm suất và kiểm tra dữ liệu.
   - Nếu hợp lệ, cập nhật ghế trống và in kết quả.
   - Nếu không hợp lệ, in thông báo lỗi.
6. Nếu chọn 3:
   - Gọi `still_open()` để lọc suất còn ghế.
   - In danh sách kết quả.
7. Nếu chọn 4:
   - In `Tạm biệt!`.
   - Kết thúc vòng lặp.
8. Nếu lựa chọn không nằm trong 1-4:
   - In thông báo không hợp lệ.
   - Tiếp tục hiển thị menu.

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

Mỗi suất chiếu có cấu trúc:

`[mã, phim, giờ, phòng, ghế trống]`

### Tiêu chí 1: Giờ chiếu tăng dần

Khóa tuple:

`(show[2], show[3])`

- `show[2]`: giờ chiếu, sắp xếp tăng dần.
- `show[3]`: phòng chiếu, sắp xếp tăng dần khi cùng giờ.

### Tiêu chí 2: Ghế trống giảm dần

Khóa tuple:

`(-show[4], show[2], show[3])`

- `-show[4]`: số ghế trống giảm dần.
- `show[2]`: giờ chiếu tăng dần nếu cùng số ghế.
- `show[3]`: phòng tăng dần nếu cùng số ghế và cùng giờ.

### Tiêu chí 3: Tên phim A-Z

Khóa tuple:

`(show[1], show[2])`

- `show[1]`: tên phim tăng dần theo alphabet.
- `show[2]`: giờ chiếu tăng dần nếu cùng tên phim.

### Cách Python so sánh tuple

Python so sánh tuple theo thứ tự từ trái sang phải:

1. So sánh phần tử đầu tiên.
2. Nếu hai phần tử bằng nhau, so sánh phần tử thứ hai.
3. Tiếp tục cho đến khi tìm được phần tử khác nhau.
4. Phần tử khác nhau đầu tiên quyết định thứ tự của hai tuple.

### Chạy tay tiêu chí 2 trên sáu suất mẫu

Khóa sử dụng:

`(-show[4], show[2], show[3])`

| Mã | Ghế trống | Giờ | Phòng | Khóa tuple |
|---|---:|---|---:|---|
| S01 | 42 | 19:30 | 3 | `(-42, "19:30", 3)` |
| S02 | 120 | 09:15 | 1 | `(-120, "09:15", 1)` |
| S03 | 42 | 09:15 | 2 | `(-42, "09:15", 2)` |
| S04 | 0 | 21:50 | 1 | `(0, "21:50", 1)` |
| S05 | 80 | 14:00 | 2 | `(-80, "14:00", 2)` |
| S06 | 42 | 19:30 | 1 | `(-42, "19:30", 1)` |

Kết quả so sánh:

| Vị trí | Mã suất | Giải thích |
|---:|---|---|
| 1 | S02 | 120 ghế, nhiều nhất |
| 2 | S05 | 80 ghế |
| 3 | S03 | 42 ghế, giờ 09:15 |
| 4 | S06 | 42 ghế, giờ 19:30, phòng 1 |
| 5 | S01 | 42 ghế, giờ 19:30, phòng 3 |
| 6 | S04 | 0 ghế, ít nhất |

Thứ tự chính xác:

`S02 -> S05 -> S03 -> S06 -> S01 -> S04`

## 4. Vì sao reverse=True sai

Nếu dùng khóa:

`(show[4], show[2], show[3])`

và đặt `reverse=True`, Python sẽ đảo chiều toàn bộ tuple.

Điều này khiến cả ba trường đều bị sắp xếp giảm dần:
- Số ghế trống giảm dần.
- Giờ chiếu giảm dần khi cùng số ghế.
- Số phòng giảm dần khi cùng số ghế và giờ.

Trong nhóm ba suất có 42 ghế:
- S01: 19:30, phòng 3.
- S06: 19:30, phòng 1.
- S03: 09:15, phòng 2.

Thứ tự sai của nhóm này là:

`S01 -> S06 -> S03`

Thứ tự đúng phải là:

`S03 -> S06 -> S01`

Cách khắc phục là chỉ đổi dấu trường số ghế trống:

`(-show[4], show[2], show[3])`

Nhờ vậy, số ghế được sắp xếp giảm dần trong khi giờ và phòng vẫn tăng dần.

## 5. Big-O, sorted và list.sort()

### Độ phức tạp của sort_shows()

Với n suất chiếu:

- Tạo khóa cho các phần tử: O(n).
- Sắp xếp bằng `sorted()`: O(n log n) trong trường hợp tổng quát.
- Tạo danh sách kết quả mới: O(n) bộ nhớ phụ.

Độ phức tạp thời gian: O(n log n).

Độ phức tạp bộ nhớ phụ: O(n).

Mỗi tiêu chí chỉ gọi `sorted()` một lần.

### Độ phức tạp của still_open()

- Lọc suất có ghế trống lớn hơn 0: O(n).
- Sắp xếp các suất còn vé: O(n log n).

Tổng thời gian: O(n log n).

### Độ phức tạp của book()

- Tìm suất theo mã: O(n).
- Kiểm tra và cập nhật số ghế: O(1).

Tổng thời gian: O(n).

### Phân biệt sorted() và list.sort()

**sorted():**
- Là hàm dựng sẵn của Python.
- Trả về một danh sách mới đã được sắp xếp.
- Không thay đổi danh sách ban đầu.
- Có thể nhận iterable và tham số `key`.

Ví dụ:

`new_shows = sorted(shows, key=lambda show: show[2])`

**list.sort():**
- Là phương thức của kiểu dữ liệu list.
- Sắp xếp trực tiếp danh sách ban đầu.
- Trả về `None`.
- Làm thay đổi thứ tự phần tử của danh sách gốc.

Ví dụ:

`result = shows.sort()`

Sau lệnh trên, `result` nhận giá trị `None`.

Bài CGV yêu cầu không thay đổi lịch gốc khi xem theo tiêu chí, vì vậy sử dụng `sorted()` để tạo danh sách mới.

## Kết luận

Chương trình sử dụng `sorted()` kết hợp khóa tuple để thực hiện ba tiêu chí sắp xếp.

Tiêu chí 2 dùng dấu âm trước số ghế trống để tạo thứ tự giảm dần mà không làm đảo chiều giờ và phòng.

Chức năng đặt vé có kiểm tra mã suất, tình trạng hết vé và số vé hợp lệ. Chức năng xem suất còn vé lọc các suất có ghế trống lớn hơn 0.

Danh sách lịch gốc được giữ nguyên khi thực hiện các thao tác sắp xếp.
