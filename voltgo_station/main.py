"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    # HOAN_THIEN
    tram = TramSac()
    lich = LichSac()
    print(MENU)

    while True:
        try:
            chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:
            break
        print()

        if chon == "0":
            print("Tạm biệt!")
            print()
            break

        try:
            if chon == "1":
                bien_so_text = input("Biển số: ")
                pin_text = input("Phần trăm pin: ")
                loai, bien_so = tram.xe_den(bien_so_text, pin_text)
                if loai == "uu_tien":
                    print(f"Đã xếp {bien_so} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {bien_so} vào hàng thường.")
                print()

            elif chon == "2":
                bien_so = tram.goi_xe()
                if bien_so is None:
                    print("Không có xe đang chờ.")
                else:
                    print(f"Mời xe {bien_so} vào trụ sạc.")
                print()

            elif chon == "3":
                bien_so_text = input("Biển số: ")
                bien_so = chuan_hoa_bien_so(bien_so_text)
                if tram.roi_hang(bien_so):
                    print(f"Xe {bien_so} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")
                print()

            elif chon == "4":
                so_uu_tien, so_thuong = tram.so_xe_cho()
                print(f"Ưu tiên ({so_uu_tien}): {noi(tram.hang_uu_tien.to_list())}")
                print(f"Thường ({so_thuong}): {noi(tram.hang_thuong.to_list())}")
                print(f"Vừa gọi: {noi(list(tram.gan_day))}")
                print()

            elif chon == "5":
                # Chức năng 5-8: in thêm "Lịch sạc: ..." sau thông báo, trừ lỗi biển số/trùng lịch.
                try:
                    bien_so_text = input("Biển số: ")
                    bien_so = chuan_hoa_bien_so(bien_so_text)
                    lich.dat_lich(bien_so)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                else:
                    print(f"Đã đặt lịch cho {bien_so}.")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")
                print()

            elif chon == "6":
                try:
                    bien_so_text = input("Biển số: ")
                    bien_so = chuan_hoa_bien_so(bien_so_text)
                    da_huy = lich.huy_lich(bien_so)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                else:
                    if da_huy:
                        print(f"Đã huỷ lịch của {bien_so}.")
                    else:
                        print("Lỗi: Không có lịch của xe này")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")
                print()

            elif chon == "7":
                bien_so = lich.hoan_tac()
                if bien_so is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bien_so}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
                print()

            elif chon == "8":
                bien_so = lich.lam_lai()
                if bien_so is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bien_so}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
                print()

            elif chon == "9":
                kwh_text = input("Số kWh: ").strip()
                try:
                    kwh = int(kwh_text)
                except ValueError:
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                if kwh < 1 or kwh > 200:
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")
                print()

            elif chon == "10":
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, ms_list, ms_linked, ms_deque in do_goi_het((20000, 40000, 80000)):
                    print(f"{n} | {ms_list:.1f} | {ms_linked:.1f} | {ms_deque:.1f}")
                print()

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
                print()

        except EOFError:
            break
        except ValueError as error:
            print(f"Lỗi: {error}")
            print()
        except Exception as error:
            print(f"Lỗi: {error}")
            print()


if __name__ == "__main__":
    main()
