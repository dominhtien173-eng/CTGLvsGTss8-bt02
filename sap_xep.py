
class Node:
    def __init__(self, code, title):
        self.code = code
        self.title = title
        self.next = None


class EditablePlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def find(self, code):
        current = self.head

        while current is not None:
            if current.code == code:
                return current
            current = current.next

        return None

    def add_song(self, code, title):
        # Chuẩn hóa dữ liệu đầu vào
        code = code.strip().upper()
        title = title.strip()

        # Không thêm bài đã tồn tại
        if self.find(code) is not None:
            return f"Bài {code} đã có trong danh sách phát."

        new_node = Node(code, title)

        # Danh sách đang rỗng
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            # Nối node mới vào cuối danh sách
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

        return f"Đã thêm: {code} - {title}"

    def insert_after(self, after_code, code, title):
        # Chuẩn hóa dữ liệu
        after_code = after_code.strip().upper()
        code = code.strip().upper()
        title = title.strip()

        # Kiểm tra trùng trước khi tìm bài mốc
        if self.find(code) is not None:
            return f"Bài {code} đã có trong danh sách phát."

        # Tìm node mốc
        current = self.find(after_code)

        if current is None:
            return f"Không tìm thấy bài {after_code} để chèn sau."

        new_node = Node(code, title)

        # Lưu liên kết phía sau node mốc trước
        new_node.next = current.next

        # Sau đó mới nối node mốc với node mới
        current.next = new_node

        # Nếu chèn sau node cuối thì cập nhật tail
        if current == self.tail:
            self.tail = new_node

        self.size += 1

        return f"Đã chèn: {code} - {title} (sau {after_code})"

    def move_to_top(self, code):
        code = code.strip().upper()

        # Tìm node cần di chuyển
        current = self.head
        previous = None

        while current is not None and current.code != code:
            previous = current
            current = current.next

        # Không tìm thấy bài
        if current is None:
            return f"Không tìm thấy bài {code} trong danh sách phát."

        # Bài đã ở đầu
        if current == self.head:
            return f"Bài {code} đã ở đầu danh sách phát."

        # Gỡ node khỏi vị trí cũ
        previous.next = current.next

        # Nếu node cần di chuyển là cuối danh sách
        # thì tail phải lùi về node đứng trước
        if current == self.tail:
            self.tail = previous

        # Đưa chính node đó lên đầu
        current.next = self.head
        self.head = current

        return f"Đã đưa lên đầu: {current.code} - {current.title}"

    def to_lines(self):
        # Danh sách rỗng
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []
        current = self.head
        index = 1

        while current is not None:
            lines.append(
                f"{index}. {current.code} - {current.title}"
            )

            index += 1
            current = current.next

        return lines


# =====================================
# CHƯƠNG TRÌNH CHẠY THỬ
# =====================================

playlist = EditablePlaylist()

print(playlist.add_song("ZM001", "Bình minh trên phố"))
print(playlist.add_song("ZM002", "Mưa đêm"))
print(playlist.add_song("ZM003", "Đường về nhà"))

print(playlist.insert_after("ZM001", "ZM004", "Phố cũ"))

print(playlist.insert_after("ZM999", "ZM005", "Gió qua thềm"))

print(playlist.insert_after("ZM001", "ZM004", "Phố cũ"))

print(playlist.insert_after("ZM003", "ZM005", "Gió qua thềm"))

print(playlist.add_song("ZM006", "Ngày nắng"))

for line in playlist.to_lines():
    print(line)

print(playlist.move_to_top("ZM001"))

print(playlist.move_to_top("ZM999"))

print(playlist.move_to_top("ZM006"))

print(playlist.add_song("ZM007", "Đêm thành phố"))

for line in playlist.to_lines():
    print(line)

print(
    f"Số bài: {playlist.size} | "
    f"bài cuối: {playlist.tail.code} - {playlist.tail.title}"
)
