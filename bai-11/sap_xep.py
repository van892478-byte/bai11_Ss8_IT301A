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

    def _chuan_hoa_ma(self, code):
        """Xóa khoảng trắng hai đầu và chuyển mã bài thành chữ hoa."""
        return str(code).strip().upper()

    def _tach_ma(self, value):
        """Lấy phần mã bài từ chuỗi 'MÃ_BÀI - TÊN_BÀI'."""
        return value.split(" - ", 1)[0]

    def _tim_node(self, ma_can_tim):
        """Tìm node theo mã, trả về (node_truoc, node_hien_tai) hoặc (None, None)."""
        node_truoc = None
        node_hien_tai = self.head

        while node_hien_tai is not None:
            if self._tach_ma(node_hien_tai.value) == ma_can_tim:
                return node_truoc, node_hien_tai
            node_truoc = node_hien_tai
            node_hien_tai = node_hien_tai.next

        return None, None

    def add_song(self, code, title):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        ma = self._chuan_hoa_ma(code)
        ten = str(title).strip()

        _, da_co = self._tim_node(ma)
        if da_co is not None:
            return f"Bài {ma} đã có trong danh sách phát."

        bai_hat = f"{ma} - {ten}"
        node_moi = Node(bai_hat)

        if self.head is None:
            # Danh sách đang trống: head và tail cùng trỏ vào node mới
            self.head = node_moi
            self.tail = node_moi
        else:
            # Nối node mới vào sau tail rồi cập nhật tail sang node mới
            self.tail.next = node_moi
            self.tail = node_moi

        self.size += 1
        return f"Đã thêm: {bai_hat}"

    def insert_after(self, after_code, code, title):
        """Chèn một bài mới ngay sau bài có mã after_code. Trả về thông báo (xem đề, mục 2.2)."""
        ma_moc = self._chuan_hoa_ma(after_code)
        ma = self._chuan_hoa_ma(code)
        ten = str(title).strip()

        # Kiểm tra trùng mã trước khi tìm bài mốc
        _, da_co = self._tim_node(ma)
        if da_co is not None:
            return f"Bài {ma} đã có trong danh sách phát."

        _, node_moc = self._tim_node(ma_moc)
        if node_moc is None:
            return f"Không tìm thấy bài {ma_moc} để chèn sau."

        bai_hat = f"{ma} - {ten}"
        node_moi = Node(bai_hat)

        # Gán next của node mới trỏ sang phần sau node mốc trước, rồi mới nối node mốc tới node mới
        node_moi.next = node_moc.next
        node_moc.next = node_moi

        # Nếu chèn ngay sau bài cuối thì phải dời tail sang node mới
        if node_moc is self.tail:
            self.tail = node_moi

        self.size += 1
        return f"Đã chèn: {bai_hat} (sau {ma_moc})"

    def move_to_top(self, code):
        """Đưa bài có mã code lên đầu danh sách phát. Trả về thông báo (xem đề, mục 2.3)."""
        ma = self._chuan_hoa_ma(code)
        node_truoc, node_can_chuyen = self._tim_node(ma)

        if node_can_chuyen is None:
            return f"Không tìm thấy bài {ma} trong danh sách phát."

        if node_can_chuyen is self.head:
            return f"Bài {ma} đã ở đầu danh sách phát."

        # Gỡ node khỏi vị trí hiện tại bằng cách nối node đứng trước sang node kế tiếp
        node_truoc.next = node_can_chuyen.next

        # Nếu bài vừa gỡ là bài cuối thì lùi tail về node đứng trước
        if node_can_chuyen is self.tail:
            self.tail = node_truoc

        # Nối chính node đó lên đầu danh sách và cập nhật head
        node_can_chuyen.next = self.head
        self.head = node_can_chuyen

        return f"Đã đưa lên đầu: {node_can_chuyen.value}"

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]

        ket_qua = []
        hien_tai = self.head
        stt = 1
        while hien_tai is not None:
            ket_qua.append(f"{stt}. {hien_tai.value}")
            hien_tai = hien_tai.next
            stt += 1
        return ket_qua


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
