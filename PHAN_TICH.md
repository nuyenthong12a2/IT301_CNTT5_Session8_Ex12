# Phân tích và thiết kế: bỏ mọi bài của một ca sĩ

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title, artist)` | 3 chuỗi `str` (có thể thừa khoảng trắng, sai hoa/thường) | `str`: "Đã thêm: MÃ - TÊN - CA_SĨ" | Bẫy 1: `(" zm002 ", " Mưa đêm ", " hoàng lan ")` → "Đã thêm: ZM002 - Mưa đêm - Hoàng Lan". Bẫy 3: sau khi tail lùi về ZM004, bài ZM007 nằm ngay sau ZM004. Bẫy 4: danh sách vừa bị bỏ hết (head = tail = None) vẫn thêm được. |
| `count_by_artist(artist)` | 1 chuỗi `str` | `int`: số bài của ca sĩ (ví dụ "Hoàng Lan" → 3) | Bẫy 1: " HOÀNG LAN " vẫn đếm đúng 3. Ca sĩ không có bài hoặc danh sách trống → 0. |
| `remove_by_artist(artist)` | 1 chuỗi `str` | `str`: "Đã bỏ k bài của X." (X là tên đã chuẩn hóa) | Bẫy 1: "hoàng lan" → "Đã bỏ 3 bài của Hoàng Lan." Bẫy 2: các bài liền nhau/ở đầu đều bị bỏ, head = ZM003. Bẫy 3: bài ở cuối bị bỏ, tail lùi về ZM004. Bẫy 4: bỏ hết → "Đã bỏ 2 bài của Hoàng Lan.", head = tail = None, size = 0. Bẫy 5: không có bài → "Không có bài nào của Lê Vy.", danh sách giữ nguyên (kể cả danh sách trống). |
| `to_lines()` | không có | `list[str]`, mỗi dòng "số. MÃ - TÊN - CA_SĨ", đánh số từ 1 | Danh sách trống → `["Danh sách phát đang trống."]` |

## 2. Giải pháp cho remove_by_artist

- Node cần giữ khi duyệt: giữ hai con trỏ. `current` là node đang xét, `previous` là node cuối cùng
  ĐƯỢC GIỮ LẠI (đứng ngay trước vị trí hiện tại trong danh sách đã lọc). Ngoài ra lưu `next_node = current.next`
  trước khi sửa liên kết.
- Sau khi gỡ một node, con trỏ duyệt có bước tiếp không? Vì sao? `previous` KHÔNG bước tiếp vì node vừa gỡ
  không còn nằm trong danh sách; `previous` vẫn là node giữ gần nhất để nối với bài giữ kế tiếp. `current` thì
  chuyển sang `next_node` (đã lưu) và nhờ vậy xét đúng bài đứng liền sau bài vừa gỡ. Nếu gỡ xong lại bước thêm
  một node nữa (kiểu `previous = previous.next` rồi `current = current.next`) thì bài liền sau bị nhảy cóc,
  còn sót lại.
- Cách xử lý các bài ở đầu danh sách: khi `previous` là None thì node bị gỡ đang ở đầu, gỡ bằng
  `head = next_node`. Nếu nhiều bài đầu cùng ca sĩ thì bước này lặp lại cho đến khi gặp bài của ca sĩ khác
  (bài này được giữ, `previous` mới thôi là None).
- Nơi xác định lại `tail`: sau vòng lặp, `tail = previous` (node được giữ cuối cùng). Nếu không còn
  bài nào được giữ thì `previous` là None nên `tail` là None (và `head` cũng đã thành None). `size` giảm 1 mỗi lần gỡ.

## 3. Chạy tay: bỏ các bài của Hoàng Lan trên ví dụ sáu bài

Danh sách ban đầu: 001(HL) → 002(HL) → 003(MK) → 004(HL) → 005(TA) → 006(TA). Ký hiệu: HL = Hoàng Lan,
MK = Minh Khôi, TA = Thu An. Khi bắt đầu: previous = None, current = 001.

| Bước | Con trỏ duyệt đang ở | Node đang xét | Gỡ hay giữ | Danh sách sau bước này |
|---|---|---|---|---|
| 1 | current = 001, previous = None | ZM001 (HL) | Gỡ: previous là None → head = 002 | 002 → 003 → 004 → 005 → 006 |
| 2 | current = 002, previous = None | ZM002 (HL) | Gỡ: head = 003 | 003 → 004 → 005 → 006 |
| 3 | current = 003, previous = None | ZM003 (MK) | Giữ: previous = 003 | 003 → 004 → 005 → 006 |
| 4 | current = 004, previous = 003 | ZM004 (HL) | Gỡ: 003.next = 005 | 003 → 005 → 006 |
| 5 | current = 005, previous = 003 | ZM005 (TA) | Giữ: previous = 005 | 003 → 005 → 006 |
| 6 | current = 006, previous = 005 | ZM006 (TA) | Giữ: previous = 006 | 003 → 005 → 006 |
| Kết thúc | current = None, previous = 006 | | tail = previous = 006 | 003 → 005 → 006; head = 003, size = 3, đã bỏ 3 bài |

## 4. Mã giả của remove_by_artist

    remove_by_artist(artist):
        artist = chuẩn hóa(artist)
        removed = 0
        previous = None
        current = head
        while current khác None:
            next_node = current.next
            if ca sĩ của current == artist:
                if previous là None:
                    head = next_node
                else:
                    previous.next = next_node
                removed = removed + 1
                size = size - 1
            else:
                previous = current
            current = next_node
        tail = previous
        if removed == 0:
            return "Không có bài nào của " + artist + "."
        return "Đã bỏ " + removed + " bài của " + artist + "."

## 5. Big-O thời gian (n là số bài)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | O(1) | Có `tail` nên nối thẳng sau tail, không phải duyệt; chuẩn hóa chuỗi coi là hằng |
| `count_by_artist` | O(n) | Duyệt mỗi node đúng một lần |
| `remove_by_artist` | O(n) | Một lần duyệt, mỗi node chỉ xét một lần và gỡ trong O(1) |
| `to_lines` | O(n) | Duyệt mỗi node một lần để tạo dòng |

Cách "tìm và bỏ một bài" lặp lại nhiều lần tốn O(n²) trong trường hợp xấu nhất (ví dụ phải bỏ k = n bài), vì
mỗi lần tìm lại duyệt từ đầu danh sách tốn O(n), lặp k lần thành O(k·n). Còn gỡ tất cả trong một lần duyệt như
`remove_by_artist` chỉ tốn O(n).