"""Bỏ mọi bài của một ca sĩ khỏi danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI - CA_SĨ"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ArtistPlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    # ---------- phương thức phụ ----------
    @staticmethod
    def _normalize_artist(artist):
        """Bỏ khoảng trắng hai đầu, viết hoa chữ cái đầu mỗi từ."""
        return artist.strip().title()

    @staticmethod
    def _artist_of(node):
        """Lấy tên ca sĩ (phần cuối) trong chuỗi "MÃ - TÊN - CA_SĨ" của node."""
        return node.value.rsplit(" - ", 1)[1]

    # ---------- 2.1 ----------
    def add_song(self, code, title, artist):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        code = code.strip().upper()
        title = title.strip()
        artist = self._normalize_artist(artist)

        text = code + " - " + title + " - " + artist

        node = Node(text)
        if self.tail is None:       # danh sách rỗng: node mới là cả head lẫn tail
            self.head = node
        else:
            self.tail.next = node   # nối ngay sau tail: O(1)
        self.tail = node
        self.size += 1
        return "Đã thêm: " + text

    # ---------- 2.2 ----------
    def count_by_artist(self, artist):
        """Trả về số bài của ca sĩ artist trong danh sách phát (xem đề, mục 2.2)."""
        artist = self._normalize_artist(artist)
        count = 0
        current = self.head
        while current is not None:
            if self._artist_of(current) == artist:
                count += 1
            current = current.next
        return count

    # ---------- 2.3 ----------
    def remove_by_artist(self, artist):
        """Bỏ mọi bài của ca sĩ artist. Trả về thông báo (xem đề, mục 2.3)."""
        artist = self._normalize_artist(artist)
        removed = 0
        previous = None             # node được GIỮ lại gần nhất
        current = self.head

        while current is not None:

            next_node = current.next    # lưu trước khi sửa liên kết
            if self._artist_of(current) == artist:
                if previous is None:
                    self.head = next_node       # gỡ ở đầu: dời head
                else:
                    previous.next = next_node   # bắc cầu qua node bị gỡ
                removed += 1
                self.size -= 1
                # không đổi previous: node vừa gỡ không còn trong danh sách
            else:
                previous = current              # node được giữ: previous bước theo
            current = next_node         # sang node đã lưu, không sót bài liền kề

        self.tail = previous    # node giữ cuối cùng; None nếu không còn bài nào
        # Nếu có node cuối được giữ thì previous.next đã là None (xem nhánh bắc cầu)

        if removed == 0:
            return "Không có bài nào của " + artist + "."
        return "Đã bỏ " + str(removed) + " bài của " + artist + "."

    # ---------- 2.4 ----------
    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]
        lines = []
        number = 1
        current = self.head
        while current is not None:
            lines.append(str(number) + ". " + current.value)
            number += 1
            current = current.next

        return lines


if __name__ == "__main__":
    playlist = ArtistPlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố", "Hoàng Lan"))
    print(playlist.add_song("  zm002 ", " Mưa đêm ", "  hoàng lan "))
    print(playlist.add_song("ZM003", "Đường về nhà", "Minh Khôi"))
    print(playlist.add_song("ZM004", "Phố cũ", "Hoàng Lan"))
    print(playlist.add_song("ZM005", "Gió qua thềm", "Thu An"))
    print(playlist.add_song("ZM006", "Ngày nắng", "Thu An"))
    print("Số bài của Hoàng Lan:", playlist.count_by_artist(" HOÀNG LAN "))
    print(playlist.remove_by_artist("hoàng lan"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.remove_by_artist("Hoàng Lan"))
    print(playlist.remove_by_artist("Thu An"))
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
    print(playlist.add_song("ZM007", "Đêm thành phố", "Minh Khôi"))
    print(playlist.remove_by_artist("minh khôi"))
    for line in playlist.to_lines():
        print(line)