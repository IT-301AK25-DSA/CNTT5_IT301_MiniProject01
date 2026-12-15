"""Test của tôi cho Phần 1: LinkedQueue, LinkedStack và LichSac.

Chạy trong thư mục voltgo_station: python -m pytest -q test_cua_toi.py
"""
import pytest

from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


# ---------- LinkedQueue ----------

def test_queue_rong():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        q.dequeue()
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        q.peek()


def test_queue_fifo_va_tai_su_dung_sau_khi_rong():
    q = LinkedQueue()
    for x in range(100):
        q.enqueue(x)
    assert q.size() == 100
    assert q.peek() == 0
    assert q.to_list() == list(range(100))

    for x in range(50):
        assert q.dequeue() == x
    assert q.size() == 50
    for x in range(100, 150):
        q.enqueue(x)
    assert q.to_list() == list(range(50, 150))

    for x in range(50, 150):
        assert q.dequeue() == x
    assert q.is_empty() is True
    assert q.size() == 0
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        q.dequeue()

    q.enqueue("lại")
    assert q.size() == 1
    assert q.dequeue() == "lại"


def test_queue_roi_hang_dau_hang():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C"]
    assert q.size() == 2
    assert q.peek() == "B"
    assert q.dequeue() == "B"
    assert q.dequeue() == "C"


def test_queue_roi_hang_giua_va_noi_lai_tail():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.roi_hang("B") is True
    assert q.to_list() == ["A", "C"]
    assert q.size() == 2
    q.enqueue("D")                 # kiểm tra tail vẫn nối đúng sau khi xoá giữa
    assert q.to_list() == ["A", "C", "D"]
    assert [q.dequeue(), q.dequeue(), q.dequeue()] == ["A", "C", "D"]
    assert q.is_empty() is True


def test_queue_roi_hang_cuoi_cap_nhat_tail():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.roi_hang("C") is True
    assert q.to_list() == ["A", "B"]
    assert q.size() == 2
    q.enqueue("D")                 # nếu tail còn trỏ C thì D sẽ không vào hàng
    assert q.to_list() == ["A", "B", "D"]
    assert q.size() == 3
    assert [q.dequeue(), q.dequeue(), q.dequeue()] == ["A", "B", "D"]


def test_queue_roi_hang_phan_tu_duy_nhat():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.is_empty() is True
    assert q.size() == 0
    q.enqueue("B")
    assert q.to_list() == ["B"]
    assert q.dequeue() == "B"


def test_queue_roi_hang_khong_co_giu_nguyen_hang():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.roi_hang("X") is False
    assert q.to_list() == ["A", "B", "C"]
    assert q.size() == 3
    assert q.dequeue() == "A"      # head không đổi
    assert q.enqueue("D") is not None
    assert q.to_list() == ["B", "C", "D"]


def test_queue_roi_hang_trung_chi_bo_phan_tu_dau_tien():
    q = LinkedQueue()
    for x in ["A", "B", "A", "C", "A"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "A", "C", "A"]
    assert q.size() == 4
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C", "A"]
    assert q.size() == 3


def test_queue_roi_hang_tren_hang_rong():
    q = LinkedQueue()
    assert q.roi_hang("A") is False
    assert q.size() == 0


# ---------- LinkedStack ----------

def test_stack_rong():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        s.pop()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        s.peek()


def test_stack_lifo_tra_ve_gia_tri_khong_phai_node():
    s = LinkedStack()
    for x in [1, 2, 3]:
        s.push(x)
    assert s.size() == 3
    assert s.peek() == 3
    ket_qua = [s.pop(), s.pop()]
    assert ket_qua == [3, 2]
    assert ket_qua[0] == 3 and not hasattr(ket_qua[0], "value")
    assert s.size() == 1
    assert s.peek() == 1
    assert s.pop() == 1
    assert s.is_empty() is True
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        s.pop()


def test_stack_clear_va_dung_lai():
    s = LinkedStack()
    for x in ["a", "b", "c"]:
        s.push(x)
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        s.peek()
    s.push("mới")
    assert s.size() == 1
    assert s.peek() == "mới"
    assert s.pop() == "mới"
    s.clear()                      # clear trên stack rỗng vẫn an toàn
    assert s.size() == 0


def test_stack_nhieu_chu_ky_push_pop():
    s = LinkedStack()
    for vong in range(20):
        for x in range(vong + 1):
            s.push(x)
        assert s.size() == vong + 1
        for x in range(vong, -1, -1):
            assert s.pop() == x
        assert s.is_empty() is True


# ---------- LichSac ----------

def test_lich_dat_va_bao_trung():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]

    with pytest.raises(ValueError, match="Xe đã có lịch sạc"):
        lich.dat_lich("51K-111.11")
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]

    # thao tác trùng không được ghi vào lịch sử
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11"]


def test_lich_huy_co_va_khong_co():
    lich = LichSac()
    for bs in ["A", "B", "C"]:
        lich.dat_lich(bs)
    assert lich.huy_lich("B") is True
    assert lich.ds_lich == ["A", "C"]
    assert lich.huy_lich("B") is False
    assert lich.ds_lich == ["A", "C"]
    assert lich.huy_lich("A") is True
    assert lich.huy_lich("C") is True
    assert lich.ds_lich == []
    assert lich.huy_lich("A") is False


def test_lich_hoan_tac_va_lam_lai_nhieu_buoc():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.dat_lich("C")
    lich.huy_lich("B")
    assert lich.ds_lich == ["A", "C"]

    assert lich.hoan_tac() == "B"          # hoàn tác huỷ -> chèn lại đúng vị trí
    assert lich.ds_lich == ["A", "B", "C"]
    assert lich.hoan_tac() == "C"          # hoàn tác đặt C
    assert lich.ds_lich == ["A", "B"]
    assert lich.hoan_tac() == "B"          # hoàn tác đặt B
    assert lich.ds_lich == ["A"]

    assert lich.lam_lai() == "B"           # làm lại đặt B
    assert lich.ds_lich == ["A", "B"]
    assert lich.lam_lai() == "C"           # làm lại đặt C
    assert lich.ds_lich == ["A", "B", "C"]
    assert lich.lam_lai() == "B"           # làm lại huỷ B
    assert lich.ds_lich == ["A", "C"]
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["A", "C"]


def test_lich_hoan_tac_lam_lai_khi_rong():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.ds_lich == []


def test_lich_thao_tac_moi_xoa_ngan_xep_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A"]
    lich.dat_lich("C")                     # thao tác mới -> không thể làm lại B
    assert lich.ds_lich == ["A", "C"]
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["A", "C"]


def test_lich_huy_lich_cung_xoa_ngan_xep_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich.huy_lich("A") is True      # thao tác mới -> xoá lịch sử làm lại
    assert lich.ds_lich == []
    assert lich.lam_lai() is None
    assert lich.ds_lich == []


def test_lich_khoi_phuc_dung_vi_tri_qua_nhieu_thao_tac():
    lich = LichSac()
    for bs in ["A", "B", "C", "D"]:
        lich.dat_lich(bs)
    assert lich.huy_lich("B") is True
    assert lich.huy_lich("D") is True
    assert lich.ds_lich == ["A", "C"]
    assert lich.hoan_tac() == "D"
    assert lich.ds_lich == ["A", "C", "D"]
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C", "D"]
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "C", "D"]
    assert lich.lam_lai() == "D"
    assert lich.ds_lich == ["A", "C"]


def test_lich_lam_lai_nhieu_lan_lien_tiep():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == []
    assert lich.lam_lai() == "A"
    assert lich.ds_lich == ["A"]
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "B"]
    assert lich.lam_lai() is None


def test_lich_dat_lai_sau_khi_hoan_tac():
    lich = LichSac()
    lich.dat_lich("A")
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == []
    lich.dat_lich("A")                     # đã bị xoá khỏi lịch nên đặt lại được
    assert lich.ds_lich == ["A"]
    assert lich.lam_lai() is None          # ngăn xếp làm lại đã bị xoá
