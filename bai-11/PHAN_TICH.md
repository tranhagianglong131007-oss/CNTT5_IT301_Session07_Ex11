# Phân tích và thiết kế: sắp xếp lại danh sách phát

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title)` | `code: str` (`strip().upper()`), `title: str` (`strip()`) | `"Đã thêm: {code} - {title}"` (cập nhật `head`, `tail`, tăng `size`) | Trùng mã `code`: `"Bài {code} đã có trong danh sách phát."` |
| `insert_after(after_code, code, title)` | `after_code: str` (`strip().upper()`), `code: str` (`strip().upper()`), `title: str` (`strip()`) | `"Đã chèn: {code} - {title} (sau {after_code})"` (nếu chèn sau `tail` thì dời `tail` sang node mới) | **Bẫy 1 (Trùng mã - kiểm tra trước):** `"Bài {code} đã có trong danh sách phát."`<br>**Bẫy 2 (Không có mốc/trống):** `"Không tìm thấy bài {after_code} để chèn sau."` |
| `move_to_top(code)` | `code: str` (`strip().upper()`) | `"Đã đưa lên đầu: {code} - {title}"` (gỡ node cũ nối lên `head`, nếu gỡ `tail` thì lùi `tail` về `prev`, giữ nguyên `size`) | **Bẫy 5a (Đã ở đầu):** `"Bài {code} đã ở đầu danh sách phát."`<br>**Bẫy 5b (Không có/trống):** `"Không tìm thấy bài {code} trong danh sách phát."` |
| `to_lines()` | Không có | `list[str]` đánh số từ 1: `["1. {code1} - {title1}", "2. ..."]` | Danh sách trống (`size == 0`): `["Danh sách phát đang trống."]` |

## 2. Giải pháp

### insert_after: thứ tự gán hai liên kết, hình vẽ khi gán ngược thứ tự
- **Thứ tự gán đúng:**
  1. Gán `new_node.next = target.next` trước (giữ tham chiếu tới phần đuôi phía sau bài mốc).
  2. Gán `target.next = new_node` sau (nối bài mốc tới node mới).
  3. *(Bẫy 3)* Nếu `target is self.tail`: cập nhật `self.tail = new_node`.
- **Hậu quả khi gán ngược thứ tự** (`target.next = new_node` trước): Mất dấu hoàn toàn chuỗi phía sau (`ZM002 -> ZM003`), đồng thời `new_node.next = target.next` khiến `new_node` tự trỏ vào chính nó tạo vòng lặp vô tận.

    Ban đầu:      head -> [ZM001] -> [ZM002] -> [ZM003] -> None

    Gán ngược:    1. [ZM001].next = [ZM004]     (Đứt liên kết tới [ZM002] -> [ZM003])
                  2. [ZM004].next = [ZM004]     (Tự trỏ chính nó)
    Kết quả lỗi:  head -> [ZM001] -> [ZM004] <-> (lặp vô tận, mất sạch phần sau)

### move_to_top: node cần giữ khi duyệt, hình vẽ hai trường hợp (bài ở giữa, bài ở cuối)
- **Node cần giữ khi duyệt:** Giữ cặp con trỏ `(prev, curr)`, trong đó **`prev`** là node đứng ngay trước `curr` để nối tắt `prev.next = curr.next` khi gỡ `curr` khỏi danh sách liên kết đơn.
- **Trường hợp 1: Bài nằm ở giữa** (đưa `ZM002` lên đầu):

    Trước: [ZM001](prev) -> [ZM002](curr) -> [ZM003](tail) -> None
    Sửa:   (1) prev.next = curr.next  (2) curr.next = head  (3) head = curr
    Sau:   [ZM002](head) -> [ZM001] -> [ZM003](tail) -> None

- **Trường hợp 2: Bài nằm ở cuối - Bẫy 4** (đưa `ZM003` lên đầu):

    Trước: [ZM001] -> [ZM002](prev) -> [ZM003](curr/tail) -> None
    Sửa:   (1) prev.next = None  (2) tail = prev  (3) curr.next = head  (4) head = curr
    Sau:   [ZM003](head) -> [ZM001] -> [ZM002](tail) -> None

## 3. Mã giả

### insert_after
- Chuẩn hóa `after_code`, `code` (`strip().upper()`), `title` (`strip()`).
- *(Bẫy 1)* Nếu tồn tại node có mã `code`: trả về `"Bài {code} đã có trong danh sách phát."`.
- *(Bẫy 2)* Tìm `target` có mã `after_code`; nếu `target is None`: trả về `"Không tìm thấy bài {after_code} để chèn sau."`.
- Tạo `new_node = Node(code, title)`; gán `new_node.next = target.next`, `target.next = new_node`.
- *(Bẫy 3)* Nếu `target is self.tail`: cập nhật `self.tail = new_node`.
- Tăng `self.size += 1` và trả về `"Đã chèn: {code} - {title} (sau {after_code})"`.

### move_to_top
- Chuẩn hóa `code` (`strip().upper()`).
- *(Bẫy 5)* Nếu `self.head is None`: trả về `"Không tìm thấy bài {code} trong danh sách phát."`; nếu `self.head.code == code`: trả về `"Bài {code} đã ở đầu danh sách phát."`.
- Khởi tạo `prev = self.head`, `curr = self.head.next`; lặp tiến `prev, curr` tới khi `curr is None` hoặc `curr.code == code`.
- Nếu `curr is None`: trả về `"Không tìm thấy bài {code} trong danh sách phát."`.
- Gỡ `curr`: `prev.next = curr.next`; *(Bẫy 4)* nếu `curr is self.tail` thì cập nhật `self.tail = prev`.
- Nối lên đầu: `curr.next = self.head`, `self.head = curr`; trả về `"Đã đưa lên đầu: {curr.code} - {curr.title}"`.

## 4. Big-O thời gian (n là số bài)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | O(n) | Duyệt kiểm tra trùng mã mất O(n); thao tác nối vào cuối qua `tail` mất O(1). |
| `insert_after` | O(n) | Duyệt kiểm tra trùng mã và tìm `after_code` mất O(n); thao tác gán liên kết chèn node mất O(1). |
| `move_to_top` | O(n) | Duyệt tuần tự tìm `(prev, curr)` mất O(n); thao tác gỡ và nối lên đầu mất O(1). |
| `to_lines` | O(n) | Duyệt qua toàn bộ n node từ `head` đến `tail` một lần duy nhất. |

Trong `move_to_top`: phần tìm tốn **O(n)**, phần gỡ và nối tốn **O(1)**.

So với list Python:
- Ở bước tìm kiếm bài, cả hai đều tốn **O(n)**. Khác biệt nằm ở bước di chuyển: `list` Python (mảng động liền kề) phải dịch chuyển toàn bộ k phần tử đứng trước sang phải một ô nhớ khi rút phần tử ở vị trí k và chèn lên đầu (**O(n)** lượt gán), trong khi danh sách liên kết đơn chỉ cập nhật 3 liên kết con trỏ trong **O(1)**.