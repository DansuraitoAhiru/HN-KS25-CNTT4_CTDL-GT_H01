"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""

from hang_doi import LinkedQueue  # nhập lớp hàng đợi cần kiểm thử


def test_roi_khach_tiem_cuoi_hang():
    q = LinkedQueue()                         # tạo một hàng đợi mới, độc lập với test khác
    q.enqueue("VX-111")                       # thêm khách thứ nhất vào hàng
    q.enqueue("VX-222")                       # thêm khách thứ hai vào hàng
    q.enqueue("VX-333")                       # thêm khách thứ ba, hiện đang ở cuối hàng

    ket_qua = q.roi_hang("VX-333")            # yêu cầu khách cuối hàng rời khỏi hàng

    assert ket_qua is True                    # phải trả True vì đã tìm thấy và xóa khách
    assert q.to_list() == ["VX-111", "VX-222"]  # hai khách còn lại phải giữ nguyên thứ tự
    assert q.size() == 2                      # số lượng phải giảm từ 3 xuống 2
    assert q.tail.value == "VX-222"           # tail phải cập nhật thành node cuối mới

    q.enqueue("VX-444")                       # thêm khách mới để kiểm tra tail có còn hoạt động không
    assert q.to_list() == ["VX-111", "VX-222", "VX-444"]  # khách mới phải nối sau VX-222
    assert q.tail.value == "VX-444"           # tail phải trỏ đến khách vừa thêm


def test_roi_khach_tiem_dau_hang():
    q = LinkedQueue()                         # tạo hàng đợi mới cho trường hợp xóa đầu hàng
    q.enqueue("VX-111")                       # thêm khách đầu tiên
    q.enqueue("VX-222")                       # thêm khách đứng sau

    ket_qua = q.roi_hang("VX-111")            # yêu cầu khách ở đầu hàng rời đi

    assert ket_qua is True                    # phải trả True vì VX-111 có trong hàng
    assert q.to_list() == ["VX-222"]          # sau khi xóa, chỉ còn VX-222
    assert q.size() == 1                      # số lượng phải còn đúng một khách
    assert q.peek() == "VX-222"               # peek phải nhìn thấy khách mới ở đầu hàng
    assert q.dequeue() == "VX-222"            # dequeue tiếp theo phải lấy đúng khách còn lại
    assert q.is_empty() is True               # lấy xong thì hàng phải rỗng
    assert q.head is None                     # hàng rỗng thì head phải là None
    assert q.tail is None                     # hàng rỗng thì tail cũng phải là None
    assert q.size() == 0                      # số lượng trong hàng rỗng phải bằng 0
