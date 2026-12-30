# Phân tích và thiết kế: đối soát hóa đơn gộp với hai sổ

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `match_brute(rooms, extras, invoice)` | `rooms`: `list[int]` (sổ tiền phòng); `extras`: `list[int]` (sổ phụ thu); `invoice`: `int` (tổng hóa đơn). Không yêu cầu sắp xếp. | Bộ `(i, j)` đầu tiên (theo thứ tự duyệt `i` rồi `j`) sao cho `rooms[i] + extras[j] == invoice`. | **Bẫy 1 (một sổ rỗng):** `None`.<br>**Bẫy 2 (cùng số tiền):** `[400], [400], 800` → `(0, 0)`; `[400, 400], [100], 800` → `None`.<br>**Bẫy 3 (không khớp):** `None`.<br>**Bẫy 4 (nhiều cặp):** trả cặp hợp lệ đầu tiên.<br>**Bẫy 5 (200.000 khoản):** $O(n \cdot m)$, quá chậm để chạy thực tế. |
| `match_two_pointers(rooms, extras, invoice)` | `rooms`, `extras`: `list[int]` **đã xếp tăng dần**; `invoice`: `int`. | `((i, j), steps)` với `rooms[i] + extras[j] == invoice` và `steps` là số lần tính tổng. | **Bẫy 1 (một sổ rỗng / khác độ dài):** `(None, 0)` khi có sổ rỗng; dừng đúng theo `i < len(rooms)` và `j >= 0`.<br>**Bẫy 2 (cùng số tiền):** `[400], [400], 800` → `((0, 0), 1)`; `[400, 400], [100], 800` → `(None, 2)`.<br>**Bẫy 3 (không khớp):** `(None, steps)` với `steps <= len(rooms) + len(extras)`.<br>**Bẫy 4 (nhiều cặp):** trả cặp hợp lệ đầu tiên gặp được.<br>**Bẫy 5 (200.000 khoản):** xong trong ~38 ms (`< 2` giây). |
| `match_hash(rooms, extras, invoice)` | `rooms`, `extras`: `list[int]` (**không cần xếp**); `invoice`: `int`. | `(i, j)` với `j` là vị trí đầu tiên của `invoice - rooms[i]` trong `extras`. | **Bẫy 1 (một sổ rỗng):** `None`.<br>**Bẫy 2 (cùng số tiền):** `[400], [400], 800` → `(0, 0)`; `[400, 400], [100], 800` → `None`.<br>**Bẫy 3 (không khớp):** `None`.<br>**Bẫy 4 (nhiều cặp):** trả cặp `(i, j)` hợp lệ đầu tiên khi duyệt `rooms`.<br>**Bẫy 5 (200.000 khoản):** xong trong ~36 ms (`< 2` giây). |
| `match_line(rooms, extras, invoice)` | `rooms`, `extras`: `list[int]` đã xếp tăng dần; `invoice`: `int`. | `"Hóa đơn <invoice>: tiền phòng <rooms[i]> + phụ thu <extras[j]>, <steps> bước"` | Gọi `match_two_pointers`: nếu không khớp trả `"Hóa đơn <invoice>: không khớp, <steps> bước"` (sổ rỗng in `0 bước`). |

## 2. Ba giải pháp (ý tưởng, các bước)

### Giải pháp 1: Vét cạn (`match_brute`)
- **Ý tưởng:** Thử lần lượt mọi cặp `(i, j)` với `i` thuộc `rooms` và `j` thuộc `extras`, gặp cặp đầu tiên có tổng bằng `invoice` thì trả về ngay. Dùng làm bản đối chiếu kiểm chứng tính đúng đắn cho hai giải pháp tối ưu.
- **Các bước:**
  - **B1:** Duyệt `i` từ `0` đến `len(rooms) - 1`.
  - **B2:** Với mỗi `i`, duyệt `j` từ `0` đến `len(extras) - 1`.
  - **B3:** Nếu `rooms[i] + extras[j] == invoice`, trả về `(i, j)`.
  - **B4:** Kết thúc cả hai vòng mà không thấy, trả về `None`.

### Giải pháp 2: Hai con trỏ trên hai list (`match_two_pointers`)
- **Ý tưởng:** Tận dụng hai sổ đã xếp tăng dần: đặt `i` ở đầu sổ tiền phòng (nhỏ nhất) và `j` ở cuối sổ phụ thu (lớn nhất). So sánh tổng hiện tại với `invoice` để loại bỏ dần ít nhất một phần tử không thể ghép cặp ở mỗi bước; dùng đúng một vòng `while` và bộ nhớ phụ $O(1)$.
- **Các bước:**
  - **B1:** Khởi tạo `i = 0`, `j = len(extras) - 1`, `steps = 0`.
  - **B2:** Lặp `while i < len(rooms) and j >= 0:`.
  - **B3:** Tăng `steps += 1`, tính `total = rooms[i] + extras[j]`.
  - **B4:** Nếu `total == invoice`, trả về `((i, j), steps)`.
  - **B5:** Nếu `total < invoice`, tăng `i += 1`; ngược lại giảm `j -= 1`.
  - **B6:** Thoát vòng lặp (một trong hai con trỏ đi hết sổ), trả về `(None, steps)`.

### Giải pháp 3: Bảng băm (`match_hash`)
- **Ý tưởng:** Không yêu cầu hai sổ đã sắp xếp. Lưu vị trí xuất hiện đầu tiên của từng khoản phụ thu trong `dict`, rồi duyệt sổ tiền phòng một lượt để tra phần bù `invoice - rooms[i]` trong thời gian trung bình $O(1)$.
- **Các bước:**
  - **B1:** Khởi tạo từ điển rỗng `extra_index = {}`.
  - **B2:** Duyệt `extras` đúng một lượt với `(j, extra_fee)`: nếu `extra_fee not in extra_index`, gán `extra_index[extra_fee] = j` (giữ vị trí đầu tiên).
  - **B3:** Duyệt `rooms` đúng một lượt với `(i, room_fee)`: tính `needed = invoice - room_fee`. Nếu `needed in extra_index`, trả về `(i, extra_index[needed])`.
  - **B4:** Kết thúc vòng duyệt mà không tìm thấy, trả về `None`.

## 3. Lưu đồ và chạy tay hai con trỏ (hóa đơn 1080, 900)

```mermaid
flowchart TD
    A["Khởi tạo: i = 0, j = len(extras) - 1, steps = 0"] --> B{"i < len(rooms) và j >= 0?"}
    B -- "Sai" --> C["Trả về (None, steps)"]
    B -- "Đúng" --> D["steps += 1; total = rooms[i] + extras[j]"]
    D --> E{"total == invoice?"}
    E -- "Đúng" --> F["Trả về ((i, j), steps)"]
    E -- "Sai" --> G{"total < invoice?"}
    G -- "Đúng" --> H["i += 1"] --> B
    G -- "Sai" --> I["j -= 1"] --> B
```

Kịch bản: `rooms = [300, 450, 450, 700, 900, 1200]`, `extras = [50, 120, 200, 380, 500]`.

**Chạy tay với hóa đơn `1080`:**

| Bước | i | j | rooms[i] + extras[j] | So với hóa đơn | Dịch |
|---|---|---|---|---|---|
| 1 | 0 | 4 | 300 + 500 = 800 | < 1080 | `i += 1` (→ 1) |
| 2 | 1 | 4 | 450 + 500 = 950 | < 1080 | `i += 1` (→ 2) |
| 3 | 2 | 4 | 450 + 500 = 950 | < 1080 | `i += 1` (→ 3) |
| 4 | 3 | 4 | 700 + 500 = 1200 | > 1080 | `j -= 1` (→ 3) |
| 5 | 3 | 3 | 700 + 380 = 1080 | == 1080 | Trả `((3, 3), 5)` |

**Chạy tay với hóa đơn `900`:**

| Bước | i | j | rooms[i] + extras[j] | So với hóa đơn | Dịch |
|---|---|---|---|---|---|
| 1 | 0 | 4 | 300 + 500 = 800 | < 900 | `i += 1` (→ 1) |
| 2 | 1 | 4 | 450 + 500 = 950 | > 900 | `j -= 1` (→ 3) |
| 3 | 1 | 3 | 450 + 380 = 830 | < 900 | `i += 1` (→ 2) |
| 4 | 2 | 3 | 450 + 380 = 830 | < 900 | `i += 1` (→ 3) |
| 5 | 3 | 3 | 700 + 380 = 1080 | > 900 | `j -= 1` (→ 2) |
| 6 | 3 | 2 | 700 + 200 = 900 | == 900 | Trả `((3, 2), 6)` |

## 4. Vì sao bỏ được một khoản; vì sao j đi từ cuối

- **Vì sao khi `rooms[i] + extras[j] < invoice` thì bỏ được `rooms[i]`:** Vì các khoản chưa xét bên trái `j` trong `extras` đều có chỉ số `k <= j` nên `extras[k] <= extras[j]` (do `extras` đã xếp tăng dần). Do đó, `rooms[i] + extras[k] <= rooms[i] + extras[j] < invoice` với mọi `k <= j`. Mọi khoản bên phải `j` đều đã bị loại ở các bước trước. Vì thế `rooms[i]` không còn có thể ghép với bất kỳ khoản nào để đạt `invoice`, nên tăng `i` là hoàn toàn an toàn.
- **Vì sao khi `rooms[i] + extras[j] > invoice` thì bỏ được `extras[j]`:** Tương tự, mọi khoản chưa xét ở `rooms` đều có chỉ số `p >= i` nên `rooms[p] >= rooms[i]`. Do đó `rooms[p] + extras[j] >= rooms[i] + extras[j] > invoice` với mọi `p >= i`. `extras[j]` không thể ghép với bất kỳ khoản nào còn lại, nên giảm `j` là hoàn toàn an toàn.
- **Vì sao `j` phải bắt đầu từ cuối sổ phụ thu:** Thử cho cả `i = 0` và `j = 0` cùng đi từ đầu với hóa đơn `1080`:
  - Tại `(0, 0)`: `300 + 50 = 350 < 1080`. Cả hai hành động `i += 1` và `j += 1` đều làm **tăng** tổng, không có hướng nào để giảm tổng và không biết chắc nên tăng con trỏ nào.
  - Nếu cố tăng `i`: lần lượt được `350, 500, 500, 750, 950, 1250` — nhảy vượt qua `1080` và **bỏ sót** cặp `(3, 3)` (`700 + 380 = 1080`); sau đó tăng `j` chỉ càng làm tổng lớn hơn `1250`.
  - Nếu cố tăng `j`: lần lượt được `350, 420, 500, 680, 800` — chạm cuối `extras` khi vẫn nhỏ hơn `1080` và kết luận sai là **không khớp**.
  - Đặt `i` ở đầu `rooms` và `j` ở cuối `extras` tạo ra hai hướng đơn điệu ngược nhau (`i += 1` tăng tổng, `j -= 1` giảm tổng), đảm bảo mỗi bước luôn loại đúng một phần tử không khả thi.

## 5. Bảng so sánh

| Tiêu chí | Vét cạn (`match_brute`) | Hai con trỏ (`match_two_pointers`) | Bảng băm (`match_hash`) |
|---|---|---|---|
| Thời gian | $O(n \cdot m)$ | $O(n + m)$ | Trung bình $O(n + m)$ |
| Bộ nhớ phụ | $O(1)$ | $O(1)$ | $O(m)$ (từ điển `extra_index`) |
| Điều kiện dữ liệu | Không cần sắp xếp | Hai sổ **phải** đã xếp tăng dần | Không cần sắp xếp |
| Số bước trên kịch bản (`1080` / `500` / `900` / `2000` / `100`) | `19` / `3` / `18` / `30` / `30` bước | `5` / `3` / `6` / `6` / `5` bước | `9` / `6` / `9` / `11` / `11` bước (gồm 5 bước dựng dict) |
| Phù hợp 200.000 khoản | Không khả thi (~$4 \times 10^{10}$ phép toán, chạy hàng giờ) | Rất phù hợp (đo thực tế **38.14 ms**, `200.005` bước với `invoice=10`) | Rất phù hợp (đo thực tế **36.10 ms** với `invoice=10`, tốn thêm ~ vài MB RAM cho dict) |

*(Số đo 200.000 khoản mỗi sổ thực hiện trên Python 3.11.9, Windows 10.)*

Lựa chọn và lý do:
- **Khi hai sổ đã xếp sẵn:** chọn **hai con trỏ (`match_two_pointers`)** vì đạt thời gian $O(n + m)$, không tốn bộ nhớ phụ ($O(1)$ so với $O(m)$ của bảng băm) và theo dõi được chính xác số bước đối soát.
- **Khi một hoặc cả hai sổ chưa xếp:** chọn **bảng băm (`match_hash`)** vì chỉ cần duyệt mỗi sổ đúng một lượt ($O(n + m)$), không tốn $O(n \log n + m \log m)$ để sắp xếp lại và giữ được chỉ số gốc của từng sổ.
- **Vì sao vẫn giữ vét cạn (`match_brute`):** mã nguồn ngắn gọn, dễ hiểu và chắc chắn đúng trong mọi trường hợp; dùng làm chuẩn đối chiếu (oracle) khi kiểm thử ngẫu nhiên cho cả hai giải pháp tối ưu.

## 6. Bộ dữ liệu thử

| Đầu vào | Mong đợi | Vét cạn | Hai con trỏ | Bảng băm |
|---|---|---|---|---|
| Thường: `ROOMS, EXTRAS, 1080` | Khớp `(3, 3)` (`700 + 380 = 1080`), 5 bước | `(3, 3)` | `((3, 3), 5)` | `(3, 3)` |
| Bẫy 1: `[], EXTRAS, 500` | Không khớp, 0 bước | `None` | `(None, 0)` | `None` |
| Bẫy 1: `ROOMS, [], 500` | Không khớp, 0 bước | `None` | `(None, 0)` | `None` |
| Bẫy 1: `[100], [1..9], 105` | Khớp `(0, 4)`, 5 bước | `(0, 4)` | `((0, 4), 5)` | `(0, 4)` |
| Bẫy 2: `[400], [400], 800` | Khớp `(0, 0)`, 1 bước | `(0, 0)` | `((0, 0), 1)` | `(0, 0)` |
| Bẫy 2: `[400, 400], [100], 800` | Không khớp (không ghép cùng sổ), 2 bước | `None` | `(None, 2)` | `None` |
| Bẫy 3: `ROOMS, EXTRAS, 2000` | Không khớp, `<= 11` bước (thực tế 6) | `None` | `(None, 6)` | `None` |
| Bẫy 3: `ROOMS, EXTRAS, 100` | Không khớp, `<= 11` bước (thực tế 5) | `None` | `(None, 5)` | `None` |
| Bẫy 4: `ROOMS, EXTRAS, 500` (nhiều cặp: `(0,2), (1,0), (2,0)`) | Cặp hợp lệ có tổng 500 | `(0, 2)` | `((0, 2), 3)` | `(0, 2)` |
| Sổ chưa xếp: `[900, 300, 700], [200, 50, 200], 500` | `match_hash` trả `(1, 0)` (vị trí `200` đầu tiên) | `(1, 0)` | `(None, 3)` *(sai do chưa xếp)* | `(1, 0)` |
| Bẫy 5: `a = range(0, 400000, 2)`, `b = range(1, 400001, 2)`, `invoice = 10` | Không khớp trong `< 2` giây | *(không chạy)* | `(None, 200005)` (~38.14 ms) | `None` (~36.10 ms) |
