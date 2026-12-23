"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng khách tiêm chờ tiêm của trung tâm VaxPoint.

Khách tiêm đến trước được tiêm trước. Mỗi phần tử trong hàng là mã tiêm chủng (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (khách tiêm sắp được tiêm)
        self.tail = None    # node cuối hàng (khách tiêm vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        # HOAN_THIEN
        value = value.strip()
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self._size += 1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        # HOAN_THIEN
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value
        

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        # HOAN_THIEN
        return self._size

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Khách tiêm có mã tiêm chủng value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        # PHA_2
        
        current = self.head          # current dùng để duyệt, bắt đầu từ node đầu hàng
        prev = None                  # prev giữ node đứng ngay trước current; đầu hàng chưa có node trước

        while current is not None:   # tiếp tục khi vẫn còn node để kiểm tra
            if current.value == value:  # kiểm tra node hiện tại có đúng mã khách cần rời hàng không

                if prev is None:     # prev None nghĩa là node cần xóa đang ở đầu hàng
                    self.head = current.next  # bỏ node đầu bằng cách cho head trỏ sang node kế tiếp
                else:                # trường hợp node cần xóa không nằm ở đầu hàng
                    prev.next = current.next  # nối node trước với node sau, bỏ current khỏi chuỗi

                if current is self.tail:  # nếu node bị xóa chính là node cuối hàng
                    self.tail = prev      # node đứng trước trở thành node cuối mới

                self._size -= 1       # xóa thành công đúng một node nên giảm số lượng đi một
                if self.head is None: # nếu sau khi xóa head rỗng thì hàng không còn node nào
                    self.tail = None  # hàng rỗng phải có cả head và tail cùng bằng None

                return True           # đã xóa node đầu tiên khớp value, kết thúc ngay

            prev = current             # chưa tìm thấy thì current hiện tại trở thành node đứng trước
            current = current.next     # chuyển sang node tiếp theo để tiếp tục tìm

        return False                   # duyệt hết mà không thấy value thì báo thất bại, không đổi hàng
