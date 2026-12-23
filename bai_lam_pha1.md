# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên: Vũ Quang Việt**
- **Lớp: CNTT4**
- **Link repository: https://github.com/DansuraitoAhiru/HN-KS25-CNTT4_CTDL-GT_H01**
- **Hệ điều hành (Windows/macOS): Windows**
- **Phiên bản Python (gõ `python --version`): python v3.14.5**

## 4.1. Phân tích độ phức tạp


| Hàm           | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                                                                                                                                                                                                                                                     |
| -------------- | --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| tim_khach_tiem | O(n)                                    | Vì nếu mà mã cần tìm ở cuối mảng hoặc không có thì dĩ nhiên hàm sẽ phải duyệt hết tất cả phần tử trong danh sách                                                                                                                                                                              |
| loc_trung      | O(n^2)                                  | Vì mỗi vòng lặp ngoài sẽ phải chạy điều kiện kiểm tra xem mã có nằm trong ket_qua không, trường hợp xấu nhất là mã tiêm trùng ở cuối ket_qua hoặc không có, thì cũng phải duyết hết danh sách ket_qua, nghĩa là cuối cùng sẽ phải mất n(n-1)/2 bước tương đương n^2 |
| goi_het        | O(n)                                    | Vì nếu danh sách có n người đang chờ, thì phải gọi hết n người cũng như lặp lại việc gọi này n lần                                                                                                                                                                                               |

## 4.2. Hàng khách tiêm chờ tiêm

> Chấm trực tiếp trên file vaxpoint/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X]  enqueue
- [X]  dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X]  size

## 4.3. Lịch tiêm có nút Hoàn tác

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [X]  huy_tiem
- [X]  hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [X]  hoan_tac đẩy thao tác vào _lam_lai
- [X]  lam_lai
- [X]  dat_tiem, huy_tiem xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file vaxpoint/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
print(la_doi_xung("ALLA"))

```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range

```

### b) Nguyên nhân

Vì hàm đang dùng hàm slice để cắt phần tử 1 và -1, nhưng nếu có 1 chuỗi đối xứng chẵn phần tử thì sau khi cắt xong nó sẽ không còn phần tử nào để xét tiếp cả. Trong khi trường hợp cơ sở đặt là == 1 sẽ không xử lý trường hợp chuỗi == 0 nên bị lỗi index.
