"""Chỉnh sửa thứ tự danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class EditablePlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    def _normalize_code(self, code):
        return code.strip().upper()

    def _normalize_title(self, title):
        return title.strip()

    def _get_code(self, node):
        return node.value.split(" - ", 1)[0]

    def _find_node(self, code):
        """Tìm và trả về node có mã tương ứng, hoặc None nếu không thấy."""
        curr = self.head
        while curr is not None:
            if self._get_code(curr) == code:
                return curr
            curr = curr.next
        return None

    def add_song(self, code, title):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        norm_code = self._normalize_code(code)
        norm_title = self._normalize_title(title)

        if self._find_node(norm_code) is not None:
            return f"Bài {norm_code} đã có trong danh sách phát."

        new_node = Node(f"{norm_code} - {norm_title}")
        if self.head is None:
            # Danh sách đang trống: head và tail cùng trỏ vào node mới
            self.head = new_node
            self.tail = new_node
        else:
            # Nối trực tiếp vào sau tail hiện tại trong O(1) và dời tail
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1
        return f"Đã thêm: {new_node.value}"

    def insert_after(self, after_code, code, title):
        """Chèn một bài mới ngay sau bài có mã after_code. Trả về thông báo (xem đề, mục 2.2)."""
        norm_after = self._normalize_code(after_code)
        norm_code = self._normalize_code(code)
        norm_title = self._normalize_title(title)

        # Bẫy 1: Kiểm tra trùng mã trước khi tìm bài mốc
        if self._find_node(norm_code) is not None:
            return f"Bài {norm_code} đã có trong danh sách phát."

        # Bẫy 2: Tìm bài mốc (trả về thông báo nếu không thấy hoặc danh sách trống)
        target = self._find_node(norm_after)
        if target is None:
            return f"Không tìm thấy bài {norm_after} để chèn sau."

        new_node = Node(f"{norm_code} - {norm_title}")

        # Gán liên kết của new_node trước để không làm rơi phần sau của danh sách
        new_node.next = target.next
        target.next = new_node

        # Bẫy 3: Nếu chèn ngay sau node cuối, cập nhật tail sang new_node
        if target is self.tail:
            self.tail = new_node

        self.size += 1
        return f"Đã chèn: {new_node.value} (sau {norm_after})"

    def move_to_top(self, code):
        """Đưa bài có mã code lên đầu danh sách phát. Trả về thông báo (xem đề, mục 2.3)."""
        norm_code = self._normalize_code(code)

        # Bẫy 5: Danh sách trống hoặc bài cần chuyển đã đứng ở đầu
        if self.head is None:
            return f"Không tìm thấy bài {norm_code} trong danh sách phát."
        if self._get_code(self.head) == norm_code:
            return f"Bài {norm_code} đã ở đầu danh sách phát."

        # Duyệt bằng hai con trỏ prev và curr để giữ liên kết phía trước
        prev = self.head
        curr = self.head.next
        while curr is not None and self._get_code(curr) != norm_code:
            prev = curr
            curr = curr.next

        if curr is None:
            return f"Không tìm thấy bài {norm_code} trong danh sách phát."

        # Gỡ curr khỏi vị trí hiện tại
        prev.next = curr.next

        # Bẫy 4: Nếu node vừa gỡ là node cuối, lùi tail về prev
        if curr is self.tail:
            self.tail = prev

        # Nối chính node curr vào đầu danh sách
        curr.next = self.head
        self.head = curr

        return f"Đã đưa lên đầu: {curr.value}"

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []
        curr = self.head
        index = 1
        while curr is not None:
            lines.append(f"{index}. {curr.value}")
            curr = curr.next
            index += 1
        return lines


if __name__ == "__main__":
    playlist = EditablePlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố"))
    print(playlist.add_song("  zm002 ", " Mưa đêm "))
    print(playlist.add_song("ZM003", "Đường về nhà"))
    print(playlist.insert_after("zm001", "ZM004", "Phố cũ"))
    print(playlist.insert_after("ZM999", "ZM005", "Gió qua thềm"))
    print(playlist.insert_after("ZM002", "zm004", "Phố cũ"))
    print(playlist.insert_after("ZM003", "ZM005", "Gió qua thềm"))
    print(playlist.add_song("ZM006", "Ngày nắng"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.move_to_top("ZM001"))
    print(playlist.move_to_top("ZM999"))
    print(playlist.move_to_top("zm006"))
    print(playlist.add_song("ZM007", "Đêm thành phố"))
    for line in playlist.to_lines():
        print(line)
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)