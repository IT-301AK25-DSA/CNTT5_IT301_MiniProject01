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

CAC_N = (1000, 2000, 4000, 8000, 16000, 32000)


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def in_lich(lich):
    """In trạng thái hiện tại của lịch sạc."""
    print(f"Lịch sạc: {noi(lich.ds_lich)}")


def in_hieu_nang():
    """In bảng thời gian (ms) lấy hết n phần tử của ba cách cài hàng đợi."""
    print(f"{'n':^6} | {'list.pop(0) (ms)':^16} | {'LinkedQueue (ms)':^16} | {'deque (ms)':^10}")
    for n, ms_list, ms_linked, ms_deque in do_goi_het(CAC_N):
        print(f"{n:^6} | {ms_list:^16.1f} | {ms_linked:^16.1f} | {ms_deque:^10.1f}")


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)

    while True:
        try:
            chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:
            print()
            print("Tạm biệt!")
            break
        print()

        try:
            if chon == "1":
                bien_so = input("Biển số: ")
                pin = input("Pin (%): ")
                loai, bs = tram.xe_den(bien_so, pin)
                if loai == "uu_tien":
                    print(f"Đã xếp {bs} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {bs} vào hàng thường.")

            elif chon == "2":
                bs = tram.goi_xe()
                if bs is None:
                    print("Không có xe trong hàng chờ.")
                else:
                    print(f"Mời xe {bs} vào trụ sạc.")

            elif chon == "3":
                bien_so = input("Biển số: ")
                bs = chuan_hoa_bien_so(bien_so)
                if tram.roi_hang(bs):
                    print(f"Đã cho xe {bs} rời hàng chờ.")
                else:
                    print(f"Không tìm thấy xe {bs} trong hàng chờ.")

            elif chon == "4":
                so_uu_tien, so_thuong = tram.so_xe_cho()
                print(f"Ưu tiên ({so_uu_tien}): {noi(tram.hang_uu_tien.to_list())}")
                print(f"Thường ({so_thuong}): {noi(tram.hang_thuong.to_list())}")
                print(f"5 xe vừa gọi: {noi(list(tram.gan_day))}")

            elif chon == "5":
                bien_so = input("Biển số: ")
                bs = chuan_hoa_bien_so(bien_so)
                lich.dat_lich(bs)
                print(f"Đã đặt lịch cho {bs}.")
                in_lich(lich)

            elif chon == "6":
                bien_so = input("Biển số: ")
                bs = chuan_hoa_bien_so(bien_so)
                if lich.huy_lich(bs):
                    print(f"Đã huỷ lịch của {bs}.")
                else:
                    print(f"Không tìm thấy lịch của {bs}.")
                in_lich(lich)

            elif chon == "7":
                bs = lich.hoan_tac()
                if bs is None:
                    print("Lỗi: Không có thao tác để hoàn tác")
                else:
                    print(f"Đã hoàn tác thao tác của {bs}.")
                in_lich(lich)

            elif chon == "8":
                bs = lich.lam_lai()
                if bs is None:
                    print("Lỗi: Không có thao tác để làm lại")
                else:
                    print(f"Đã làm lại thao tác của {bs}.")
                in_lich(lich)

            elif chon == "9":
                kwh_text = input("Số kWh: ").strip()
                try:
                    kwh = int(kwh_text)
                except ValueError:
                    raise ValueError("Số kWh phải là số nguyên không âm")
                tien = tien_sac(kwh)
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien)}")

            elif chon == "10":
                in_hieu_nang()

            elif chon == "0":
                print("Tạm biệt!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")

        except EOFError:
            print()
            print("Tạm biệt!")
            break
        except Exception as error:
            print(f"Lỗi: {error}")

        print()


if __name__ == "__main__":
    main()
