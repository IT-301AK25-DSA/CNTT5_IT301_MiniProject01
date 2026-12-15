# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** (Điền họ và tên của bạn)
- **Lớp:** (Điền lớp)
- **Link repository:** (Dán link repository `[Tên Lớp]_IT301_MiniProject01` sau khi upload)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel(R) Core(TM) 7 240H; Windows 11 Home Single Language 10.0.26300; Python 3.15.2

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`, `_size`) | `enqueue`: O(1) ở `tail`; `dequeue`/`peek`: O(1) ở `head`; `is_empty`, `size`: O(1) | Đúng mô hình FIFO; thêm cuối và lấy đầu đều O(1); không phải dời phần tử; đáp ứng yêu cầu tự cài bằng `Node` | `list` + `pop(0)`: `pop(0)` là O(n) vì phải dời n-1 phần tử, lấy hết n phần tử thành O(n²); `collections.deque` cũng O(1) hai đầu nhưng đề yêu cầu hàng chờ chính dùng `LinkedQueue` tự cài |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) + biến đếm `_lien_tiep` | Kiểm tra rỗng O(1); `dequeue` O(1); cập nhật biến đếm và `gan_day` O(1) ⇒ `goi_xe` O(1) | Giữ được FIFO riêng trong từng loại xe, đồng thời luân phiên tối đa 3 xe ưu tiên liên tiếp bằng một bộ đếm O(1) | Một `list` chung sắp theo độ ưu tiên: chèn/xoá O(n), khó giữ thứ tự đến trong cùng loại; heap O(log n) là không cần thiết và không bảo đảm FIFO trong cùng mức ưu tiên |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang` duyệt danh sách liên kết, bỏ node đầu tiên khớp giá trị | Tìm node khớp và node trước: O(n); nối lại con trỏ, cập nhật `head`/`tail`/`_size`: O(1) ⇒ xấu nhất O(n) | Không cần dời phần tử như `list`; xoá đúng node ở đầu, giữa hoặc cuối đều chỉ sửa vài con trỏ; hàng không có xe thì giữ nguyên | `list.remove`/`del`: tìm O(n) rồi dời phần tử O(n) nên hằng số lớn hơn; `deque.remove` cũng O(n) và phải duyệt từ đầu; bảng băm + danh sách liên kết cho O(1) nhưng tốn bộ nhớ và phức tạp không cần thiết |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` động `ds_lich` + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `dat_lich`: kiểm tra trùng O(n), `append` O(1), `push`/`clear` O(1) ⇒ O(n); `huy_lich`: `index`/`pop` O(n), `push` O(1) ⇒ O(n); `hoan_tac`, `lam_lai`: `pop`/`push` O(1) + `remove`/`insert` trên list O(n) ⇒ O(n) | `list` cho phép chèn lại đúng `vi_tri` đã lưu khi hoàn tác thao tác huỷ; hai ngăn xếp LIFO cài bằng `LinkedStack` lưu thao tác O(1), thao tác mới xoá sạch ngăn xếp làm lại | Chỉ dùng `list` làm cả lịch sử cũng được nhưng đề yêu cầu dùng `LinkedStack`; dùng danh sách liên kết cho `ds_lich` thì chèn/xoá theo vị trí vẫn phải duyệt O(n) mà truy cập kém tiện hơn |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` (`gan_day`) | `append` O(1); tự động bỏ xe cũ nhất O(1); duyệt/xem tối đa 5 phần tử O(1) | Kích thước cố định 5, tự cắt phần tử cũ, giữ đúng thứ tự gọi (cũ → mới); thao tác thêm O(1) | `list` không giới hạn phải tự kiểm tra và `del phan_tu[0]` (O(5) ≈ O(1) nhưng phải viết thêm); ngăn xếp không phù hợp vì cần xem cả 5 xe theo thứ tự |
| Tính tiền theo bậc (FR-08) | Đệ quy trên `bang_gia` (list các cặp `(số kWh của bậc, đơn giá)`) | Mỗi lời gọi xử lý một bậc, độ sâu bằng số bậc k ⇒ O(k) thời gian, O(k) ngăn xếp đệ quy; với `BANG_GIA` có 3 bậc thì xem như O(1) | Đúng yêu cầu đệ quy; bảng giá tách riêng nên đổi giá/thêm bậc không phải sửa logic; không dùng vòng lặp, `sum`, comprehension | Viết `if/elif` cứng cho từng bậc: nhanh nhưng không linh hoạt khi đổi bảng giá; vòng lặp `for` O(k) tương đương nhưng đề yêu cầu tính bằng đệ quy |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Tạo node và nối ngay sau `tail`, cập nhật `head`/`tail`/`_size` với số thao tác hằng số. |
| LinkedQueue.dequeue | O(1) | Lấy giá trị ở `head`, dời `head = head.next` và cập nhật `tail`/`_size` với số thao tác hằng số. |
| LinkedQueue.roi_hang | O(n) | Phải duyệt từ `head` để tìm node khớp (và node đứng trước); sau khi tìm được thì nối lại con trỏ O(1). |
| LichSac.huy_lich | O(n) | `list.index` tìm vị trí O(n) và `list.pop` dời các phần tử sau vị trí đó O(n); `push`/`clear` trên ngăn xếp chỉ O(1). |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | `pop`/`push` ngăn xếp O(1) nhưng `list.insert(vi_tri, bien_so)` phải dời các phần tử sau `vi_tri` nên tốn O(n). |
| TramSac.xe_den | O(n) | Chuẩn hoá biển số và kiểm tra pin O(1), nhưng phải duyệt hai hàng chờ để kiểm tra trùng biển số nên tốn O(n); `enqueue` O(1). |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra rỗng, `dequeue` ở một trong hai hàng O(1), cập nhật bộ đếm và `append` vào `deque(maxlen=5)` O(1). |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
  n    | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
 1000  |       0.0        |       0.1        |    0.0    
 2000  |       0.1        |       0.3        |    0.0    
 4000  |       0.6        |       0.4        |    0.1    
 8000  |       2.6        |       0.7        |    0.1    
16000  |       12.9       |       1.5        |    0.3    
32000  |       56.9       |       3.0        |    0.6    
```

Nhận xét: khi n gấp đôi, ở các mức đủ lớn (4000 → 8000 → 16000 → 32000) thời gian cột `list.pop(0)` tăng khoảng 4–5 lần (0,6 → 2,6 → 12,9 → 56,9 ms) vì mỗi lần `pop(0)` phải dời n-1 phần tử còn lại nên tổng thời gian là O(n²). Hai cột `LinkedQueue` và `deque` tăng khoảng 2 lần khi n gấp đôi (0,4 → 0,7 → 1,5 → 3,0 ms và 0,1 → 0,1 → 0,3 → 0,6 ms), đúng với chi phí O(1) mỗi lần lấy nên tổng là O(n); ở n nhỏ (1000, 2000) số đo `deque` bị làm tròn về 0,0 ms nên chưa thấy rõ quy luật. Kết luận: với hàng chờ của VoltGo nên dùng `LinkedQueue` (hoặc `collections.deque` nếu được phép dùng thư viện) thay vì `list.pop(0)`, và `deque(maxlen=5)` chỉ dùng cho danh sách 5 xe vừa gọi.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) thời gian, O(1) bộ nhớ thêm | Duyệt một lượt `ds_phien`, cộng dồn `phien["kwh"]`; danh sách rỗng trả 0; không làm thay đổi đầu vào. Giữ nguyên. |
| ai_bo_phien_xong | Sai | O(n²) xấu nhất (n lần `remove` O(n)), O(1) bộ nhớ thêm | Vừa duyệt `for phien in ds_phien` vừa `ds_phien.remove(phien)` nên sau khi xoá, iterator bỏ qua phần tử kế tiếp (ví dụ hai phiên `"xong"` liên tiếp sẽ sót một phiên); hàm còn trả về và làm thay đổi chính `ds_phien`, trái yêu cầu. Bản sửa `bo_phien_xong` tạo list mới trong một lượt O(n). |
| ai_dem_luot | Đúng kết quả nhưng chưa hiệu quả | O(n²) xấu nhất, O(k) bộ nhớ thêm (k là số biển số khác nhau) | Kết quả đúng (đủ số lượt, đúng thứ tự xuất hiện đầu tiên, không sửa đầu vào) nhưng mỗi vòng lại tạo list `[cap[0] for cap in ket_qua]` để kiểm tra trùng và gọi `ds_bien_so.count(bs)` (O(n)); tổng chi phí O(n²). Bản sửa `dem_luot` dùng `dict` đếm một lượt nên O(n). |
