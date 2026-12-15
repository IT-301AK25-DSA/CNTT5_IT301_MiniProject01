# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | OpenCode (trợ lý lập trình AI) | (Dán link chia sẻ cuộc trò chuyện của bạn) | Phần 2: hoàn thiện `tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`; đánh giá và viết bản sửa cho `ai_thong_ke.py`; điền `PHAN_TICH.md` |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | giữ | `[]` → `0`; `[{"kwh": 0}, {"kwh": 10}, {"kwh": 25}]` → `35`; list đầu vào không đổi | Đúng yêu cầu, duyệt một lượt O(n), không có lỗi biên nên giữ nguyên. |
| ai_bo_phien_xong | sửa (thay bằng `bo_phien_xong`) | `[{"bien_so": "A", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "B", "kwh": 20, "trang_thai": "xong"}, {"bien_so": "C", "kwh": 30, "trang_thai": "dang_sac"}]`: hàm AI trả về còn cả `B` (trạng thái `"xong"`) và list gốc bị mất `A`; `bo_phien_xong` trả `[C]`, list gốc vẫn đủ 3 phần tử. Thử thêm `[]` → `[]`, toàn phiên `"xong"` → `[]`. | Duyệt list trong lúc `remove` làm iterator nhảy qua phần tử ngay sau phần tử vừa xoá, đồng thời vi phạm yêu cầu "không làm thay đổi `ds_phien`". Bản sửa duyệt một lượt, thêm phiên chưa xong vào list mới nên O(n). |
| ai_dem_luot | sửa (tối ưu bằng `dem_luot`) | `["51K-111.11", "30A-222.22", "51K-111.11"]` → cả hai bản đều cho `[("51K-111.11", 2), ("30A-222.22", 1)]`; `[]` → `[]`. Với n biển số đôi một khác nhau, bản AI tạo list `ket_qua` và quét lại ở mỗi vòng, cộng thêm `count` O(n) nên tổng O(n²); bản `dem_luot` chỉ duyệt một lượt O(n). | Kết quả đúng nhưng chi phí bậc hai, dữ liệu lớn sẽ chậm. Bản sửa dùng `dict` để đếm; `dict` của Python giữ thứ tự chèn nên `list(dem.items())` vẫn đúng thứ tự xuất hiện đầu tiên. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Đoạn mã AI gợi ý (trong `ai_bo_phien_xong`):**
  ```python
  for phien in ds_phien:
      if phien["trang_thai"] == "xong":
          ds_phien.remove(phien)
  return ds_phien
  ```
- **Lỗi:** xoá phần tử khỏi `ds_phien` ngay trong lúc đang duyệt bằng `for ... in ds_phien` làm chỉ số của iterator nhảy qua phần tử kế tiếp, nên nếu có hai phiên `"xong"` liền nhau thì phiên thứ hai bị bỏ sót và vẫn nằm trong kết quả. Ngoài ra hàm trả về chính `ds_phien` đã bị xoá nên làm thay đổi dữ liệu đầu vào, trái với yêu cầu.
- **Dữ liệu thử làm lộ lỗi:** `ds = [{"bien_so": "A", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "B", "kwh": 20, "trang_thai": "xong"}, {"bien_so": "C", "kwh": 30, "trang_thai": "dang_sac"}]`. Gọi `ai_bo_phien_xong(ds)` cho kết quả gồm `B` (vẫn `"xong"`) và `C`, đồng thời `ds` gốc chỉ còn 2 phần tử. Với dữ liệu chỉ có một phiên `"xong"` đứng trước phiên khác trạng thái thì lỗi không lộ ra, nên phải thử trường hợp hai phiên `"xong"` liên tiếp.
- **Cách sửa:** viết `bo_phien_xong` duyệt một lượt, tạo list mới và chỉ thêm các phiên có `phien["trang_thai"] != "xong"`, giữ nguyên thứ tự; kết quả đúng là `[C]`, `ds` gốc không đổi, độ phức tạp O(n).
- **Trường hợp tương tự ở `ai_dem_luot`:** hàm đúng kết quả nhưng chậm O(n²) do vừa tạo list vừa gọi `.count()` trong mỗi vòng; đã kiểm chứng bằng bộ biển số toàn khác nhau và thay bằng `dem_luot` dùng `dict` đếm một lượt O(n).
- **Các trường hợp biên đã dùng để kiểm chứng mã AI viết ở Phần 2:** pin `19` vào hàng ưu tiên còn pin `20` vào hàng thường; pin `-1`, `101`, `"abc"`, `""`, `15.5` báo `ValueError("Pin phải là số nguyên từ 0 đến 100")`; gọi 3 xe ưu tiên liên tiếp thì xe thứ tư phải là xe thường (nếu có), gọi xe thường xong bộ đếm về 0; `gan_day` chỉ giữ 5 xe gọi gần nhất; `tien_sac(0) = 0`, `tien_sac(10) = 35000`, `tien_sac(20) = 75000`, `tien_sac(35) = 137500`; hoàn tác/làm lại nhiều bước liên tiếp và thao tác mới phải xoá ngăn xếp làm lại.
