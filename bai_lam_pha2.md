# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên: Vũ Quang Việt**
- **Lớp: CNTT4**
- **Link repository: https://github.com/DansuraitoAhiru/HN-KS25-CNTT4_CTDL-GT_H01**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini): ChatGPT**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng: https://chatgpt.com/share/6b2b8025-2ab8-83ee-a7c4-b2d8c681eedd**

## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file vaxpoint/hang_doi.py (phương thức roi_hang).

- [X]  roi_hang

## 4.7. Kiểm thử roi_hang với pytest

Em chạy lệnh:

```
python -m pytest -q test_roi_hang.py
```

Kết quả:

```
..                                                                       [100%]
2 passed in 0.05s
```

Hai bài test đều chạy thành công:

* `test_roi_khach_tiem_cuoi_hang`: kiểm tra xóa khách cuối hàng, sau đó thêm khách mới và kiểm tra lại thứ tự.
* `test_roi_khach_tiem_dau_hang`: kiểm tra xóa khách đầu hàng và gọi `dequeue()` để chắc chắn khách tiếp theo vẫn được lấy đúng.

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy `python kiem_chung.py`

```
TH1. Hàng rỗng, gọi roi_hang("VX-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có VX-111, khách tiêm đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng VX-111, VX-222, VX-333; khách tiêm cuối rời hàng, sau đó thêm VX-444
   roi_hang trả True; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm VX-444: to_list() = ['VX-111', 'VX-222', 'VX-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng VX-111, VX-222; gọi roi_hang("VX-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False
```

Kết quả đối chiếu với yêu cầu mục 4.6:


| Trường hợp                                                          | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
| ---------------------------------------------------------------------- | --------------------------- | ------------------ |
| TH1. Hàng rỗng                                                       | Đúng                      | Không có         |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng       | Đúng                      | Không có         |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới | Đúng                      | Không có         |
| TH4. Mã tiêm chủng không có trong hàng                           | Đúng                      | Không có         |

Cả 4 trường hợp đều cho kết quả đúng. Ở TH3 và TH4, `head is None` và `tail is None` đều là `False` vì hàng vẫn còn khách. Sau khi xóa khách cuối ở TH3, em thử thêm khách mới và thứ tự hàng vẫn đúng.

### b) Độ phức tạp của roi\_hang


| Bước                                                              | Độ phức tạp (xấu nhất) | Lý do                                                                                              |
| ------------------------------------------------------------------- | ---------------------------- | --------------------------------------------------------------------------------------------------- |
| Tìm node có giá trị`value`                                      | O(n)                         | Có thể phải duyệt hết hàng mới tìm thấy node hoặc xác định mã không có trong hàng. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)                         | Chỉ cần thay đổi liên kết`next`và cập nhật`head`hoặc`tail`nếu cần.                      |

Nếu đổi sang danh sách liên kết đôi thì độ phức tạp của cả hàm `roi_hang` vẫn là **O(n)**. Danh sách liên kết đôi giúp việc gỡ node thuận tiện hơn vì có thể biết node đứng trước, nhưng vẫn phải tìm node theo `value`, nên bước tìm kiếm vẫn mất O(n)

> Hai hàm test chấm trực tiếp trên file vaxpoint/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
(Dán kết quả vào đây – xoá dòng này)

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
(Dán toàn bộ kết quả vào đây – xoá dòng này)

```


| Trường hợp                                                          | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
| ---------------------------------------------------------------------- | --------------------------- | ------------------ |
| TH1. Hàng rỗng                                                       |                             |                    |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng       |                             |                    |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới |                             |                    |
| TH4. Mã tiêm chủng không có trong hàng                           |                             |                    |

### b) Độ phức tạp của roi_hang


| Bước                                                              | Độ phức tạp (xấu nhất) | Lý do (một câu) |
| ------------------------------------------------------------------- | ---------------------------- | ------------------ |
| Tìm node có giá trị value                                       |                              |                    |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) |                              |                    |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

(Viết 1-2 câu – xoá dòng này)
