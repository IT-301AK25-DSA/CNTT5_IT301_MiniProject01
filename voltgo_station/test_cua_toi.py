"""Test của tôi cho Phần 1 (FR-01 - FR-03): LinkedQueue, LinkedStack và LichSac.

Quy ước C-06: chỉ dùng assert; kiểm tra ngoại lệ bằng try/except.
"""

from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def phai_bao_loi(loai_loi, thong_bao, ham):
    """Chạy ham và yêu cầu ham báo đúng loại ngoại lệ với đúng thông báo."""
    try:
        ham()
    except loai_loi as error:
        assert str(error) == thong_bao, f"thông báo sai: {str(error)!r}"
    except Exception as error:  # cố ý bắt mọi lỗi sai kiểu để báo test thất bại
        assert False, f"báo sai loại lỗi: {type(error).__name__}: {error}"
    else:
        assert False, "không báo lỗi như yêu cầu"


# ---------- FR-01: LinkedQueue ----------

def test_queue_rong_va_ngoai_le():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []
    assert q.head is None
    assert q.tail is None
    assert q._size == 0
    phai_bao_loi(IndexError, "hàng đợi rỗng", q.dequeue)
    phai_bao_loi(IndexError, "hàng đợi rỗng", q.peek)
    # gọi lỗi xong hàng vẫn rỗng, không thay đổi trạng thái
    assert q.is_empty() is True
    assert q.size() == 0


def test_queue_enqueue_cap_nhat_head_tail_size():
    q = LinkedQueue()
    q.enqueue("A")
    assert q._size == 1
    assert q.head is not None and q.tail is q.head
    assert q.head.value == "A"
    assert q.head.next is None

    q.enqueue("B")
    assert q._size == 2
    assert q.head.value == "A"
    assert q.tail.value == "B"
    assert q.head.next is q.tail
    assert q.tail.next is None
    assert q.size() == 2

    q.enqueue("C")
    assert q._size == 3
    assert q.head.value == "A"
    assert q.head.next.value == "B"
    assert q.head.next.next is q.tail
    assert q.tail.value == "C"
    assert q.tail.next is None
    assert q.to_list() == ["A", "B", "C"]


def test_queue_fifo_va_lay_het_roi_them_lai():
    q = LinkedQueue()
    for x in range(100):
        q.enqueue(x)
    assert q.size() == 100
    assert q.peek() == 0
    for x in range(100):
        assert q.dequeue() == x
        assert q.size() == 99 - x
    assert q.is_empty() is True
    assert q.head is None
    assert q.tail is None
    assert q._size == 0
    phai_bao_loi(IndexError, "hàng đợi rỗng", q.dequeue)

    # lấy hết rồi thêm lại vẫn hoạt động đúng
    q.enqueue("mới")
    assert q.size() == 1
    assert q.head is q.tail
    assert q.head.value == "mới"
    assert q.tail.next is None
    assert q.peek() == "mới"
    assert q.dequeue() == "mới"
    assert q.is_empty() is True


def test_queue_dequeue_phan_tu_cuoi_dat_head_tail_none():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.dequeue() == "A"
    assert q.head is None
    assert q.tail is None
    assert q._size == 0
    assert q.size() == 0
    assert q.is_empty() is True
    phai_bao_loi(IndexError, "hàng đợi rỗng", q.dequeue)
    q.enqueue("B")
    assert q.head is q.tail
    assert q.head.value == "B"
    assert q.dequeue() == "B"


def test_queue_dequeue_cap_nhat_tung_buoc():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.dequeue() == "A"
    assert q.size() == 2
    assert q.head.value == "B"
    assert q.tail.value == "C"
    assert q.head.next is q.tail
    assert q.peek() == "B"
    assert q.dequeue() == "B"
    assert q.size() == 1
    assert q.head is q.tail
    assert q.head.value == "C"
    assert q.head.next is None
    assert q.peek() == "C"
    assert q.dequeue() == "C"
    assert q.size() == 0
    assert q.head is None and q.tail is None


def test_queue_roi_hang_dau():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    node_b = q.head.next
    node_c = q.tail
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C"]
    assert q.size() == 2
    assert q._size == 2
    assert q.head is node_b
    assert q.head.value == "B"
    assert q.tail is node_c
    assert q.tail.value == "C"
    assert q.head.next is q.tail
    assert q.tail.next is None
    assert [q.dequeue(), q.dequeue()] == ["B", "C"]
    assert q.is_empty() is True
    assert q.tail is None


def test_queue_roi_hang_giua():
    q = LinkedQueue()
    for x in ["A", "B", "C", "D"]:
        q.enqueue(x)
    assert q.roi_hang("B") is True
    assert q.to_list() == ["A", "C", "D"]
    assert q.size() == 3
    assert q.head.value == "A"
    assert q.tail.value == "D"
    assert q.head.next.value == "C"
    assert q.head.next.next is q.tail
    assert q.tail.next is None
    # nối tiếp vào tail sau khi xoá giữa vẫn đúng
    q.enqueue("E")
    assert q.to_list() == ["A", "C", "D", "E"]
    assert [q.dequeue(), q.dequeue(), q.dequeue(), q.dequeue()] == ["A", "C", "D", "E"]
    assert q.is_empty() is True


def test_queue_roi_hang_cuoi():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.roi_hang("C") is True
    assert q.to_list() == ["A", "B"]
    assert q.size() == 2
    assert q.head.value == "A"
    assert q.tail.value == "B"
    assert q.tail.next is None
    # nếu tail không được cập nhật thì enqueue tiếp sẽ sai
    q.enqueue("D")
    assert q.to_list() == ["A", "B", "D"]
    assert q.size() == 3
    assert q.tail.value == "D"
    assert [q.dequeue(), q.dequeue(), q.dequeue()] == ["A", "B", "D"]


def test_queue_roi_hang_phan_tu_duy_nhat():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.is_empty() is True
    assert q.size() == 0
    assert q._size == 0
    assert q.head is None
    assert q.tail is None
    assert q.roi_hang("A") is False
    q.enqueue("B")
    assert q.to_list() == ["B"]
    assert q.head is q.tail
    assert q.head.value == "B"
    assert q.dequeue() == "B"


def test_queue_roi_hang_khong_co_giu_nguyen():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    head_cu = q.head
    tail_cu = q.tail
    assert q.roi_hang("X") is False
    assert q.to_list() == ["A", "B", "C"]
    assert q.size() == 3
    assert q._size == 3
    assert q.head is head_cu
    assert q.tail is tail_cu
    assert q.head.value == "A"
    assert q.tail.value == "C"
    assert q.tail.next is None

    rong = LinkedQueue()
    assert rong.roi_hang("A") is False
    assert rong.is_empty() is True
    assert rong.head is None and rong.tail is None and rong._size == 0


def test_queue_roi_hang_trung_chi_bo_phan_tu_dau_tien():
    q = LinkedQueue()
    for x in ["A", "B", "A", "C", "A"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "A", "C", "A"]
    assert q.size() == 4
    assert q.head.value == "B"
    assert q.tail.value == "A"
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C", "A"]
    assert q.size() == 3
    assert q.head.value == "B"
    assert q.tail.value == "A"
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C"]
    assert q.size() == 2
    assert q.tail.value == "C"
    assert q.tail.next is None
    assert q.roi_hang("A") is False
    assert q.to_list() == ["B", "C"]
    assert q.size() == 2
    assert [q.dequeue(), q.dequeue()] == ["B", "C"]


# ---------- FR-02: LinkedStack ----------

def test_stack_rong_va_ngoai_le():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0
    assert s.head is None
    assert s._size == 0
    phai_bao_loi(IndexError, "ngăn xếp rỗng", s.pop)
    phai_bao_loi(IndexError, "ngăn xếp rỗng", s.peek)
    assert s.is_empty() is True
    assert s.size() == 0
    s.clear()                       # clear trên ngăn xếp rỗng vẫn an toàn
    assert s.size() == 0
    assert s.head is None


def test_stack_push_peek_pop_du_gia_tri_va_size():
    s = LinkedStack()
    s.push(1)
    assert s._size == 1
    assert s.head is not None
    assert s.head.value == 1
    assert s.head.next is None
    s.push(2)
    assert s._size == 2
    assert s.head.value == 2
    assert s.head.next.value == 1
    assert s.head.next.next is None
    s.push(3)
    assert s._size == 3
    assert s.head.value == 3
    assert s.head.next.value == 2
    assert s.head.next.next.value == 1
    assert s.head.next.next.next is None

    assert s.peek() == 3
    assert s.size() == 3            # peek không lấy ra
    assert s.pop() == 3
    assert s.size() == 2
    assert s.peek() == 2
    assert s.pop() == 2
    assert s.size() == 1
    assert s.peek() == 1
    assert s.pop() == 1
    assert s.size() == 0
    assert s.is_empty() is True
    assert s.head is None
    assert s._size == 0
    phai_bao_loi(IndexError, "ngăn xếp rỗng", s.pop)
    phai_bao_loi(IndexError, "ngăn xếp rỗng", s.peek)

    # dùng lại sau khi rỗng
    s.push("mới")
    assert s.size() == 1
    assert s.peek() == "mới"
    assert s.pop() == "mới"
    assert s.is_empty() is True


def test_stack_lifo_nhieu_phan_tu():
    s = LinkedStack()
    for x in range(50):
        s.push(x)
        assert s.size() == x + 1
        assert s.peek() == x
    for x in range(49, -1, -1):
        assert s.peek() == x
        assert s.pop() == x
        assert s.size() == x
    assert s.is_empty() is True
    assert s.head is None
    assert s._size == 0


def test_stack_clear_va_dung_lai():
    s = LinkedStack()
    for x in ["a", "b", "c"]:
        s.push(x)
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0
    assert s.head is None
    assert s._size == 0
    phai_bao_loi(IndexError, "ngăn xếp rỗng", s.pop)
    phai_bao_loi(IndexError, "ngăn xếp rỗng", s.peek)
    s.push("x")
    s.push("y")
    assert s.size() == 2
    assert s.peek() == "y"
    assert s.pop() == "y"
    assert s.pop() == "x"
    assert s.is_empty() is True


# ---------- FR-03: LichSac ----------

def test_lich_dat_lich_ghi_dung_va_chan_trung():
    lich = LichSac()
    assert lich.ds_lich == []
    lich.dat_lich("A")
    assert lich.ds_lich == ["A"]
    assert lich._lich_su.size() == 1
    assert lich._lich_su.peek() == ("dat", "A")
    assert lich._lam_lai.size() == 0

    lich.dat_lich("B")
    assert lich.ds_lich == ["A", "B"]
    assert lich._lich_su.size() == 2
    assert lich._lich_su.peek() == ("dat", "B")

    phai_bao_loi(ValueError, "Xe đã có lịch sạc", lambda: lich.dat_lich("A"))
    assert lich.ds_lich == ["A", "B"]
    assert lich._lich_su.size() == 2          # thao tác trùng không được ghi gì
    assert lich._lich_su.peek() == ("dat", "B")
    assert lich._lam_lai.size() == 0


def test_lich_huy_lich_co_va_khong_co():
    lich = LichSac()
    for bs in ["A", "B", "C"]:
        lich.dat_lich(bs)
    assert lich.huy_lich("B") is True
    assert lich.ds_lich == ["A", "C"]
    assert lich._lich_su.size() == 4
    assert lich._lich_su.peek() == ("huy", "B", 1)

    assert lich.huy_lich("B") is False
    assert lich.ds_lich == ["A", "C"]
    assert lich._lich_su.size() == 4          # không có thì không ghi
    assert lich._lich_su.peek() == ("huy", "B", 1)

    assert lich.huy_lich("A") is True
    assert lich.ds_lich == ["C"]
    assert lich._lich_su.peek() == ("huy", "A", 0)
    assert lich.huy_lich("C") is True
    assert lich.ds_lich == []
    assert lich._lich_su.peek() == ("huy", "C", 0)
    assert lich.huy_lich("C") is False
    assert lich._lich_su.size() == 6


def test_lich_hoan_tac_khi_rong():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.ds_lich == []
    assert lich._lich_su.size() == 0
    assert lich._lam_lai.size() == 0


def test_lich_lam_lai_khi_rong():
    lich = LichSac()
    assert lich.lam_lai() is None
    assert lich.ds_lich == []
    lich.dat_lich("A")
    assert lich.lam_lai() is None             # chưa hoàn tác thì không có gì làm lại
    assert lich.ds_lich == ["A"]
    assert lich._lich_su.size() == 1
    assert lich._lam_lai.size() == 0


def test_lich_hoan_tac_thao_tac_dat():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A"]
    assert lich._lich_su.size() == 1
    assert lich._lich_su.peek() == ("dat", "A")
    assert lich._lam_lai.size() == 1
    assert lich._lam_lai.peek() == ("dat", "B")

    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == []
    assert lich._lich_su.size() == 0
    assert lich._lam_lai.size() == 2
    assert lich._lam_lai.peek() == ("dat", "A")
    assert lich.hoan_tac() is None
    assert lich._lam_lai.size() == 2


def test_lich_hoan_tac_thao_tac_huy_khoi_phuc_vi_tri():
    lich = LichSac()
    for bs in ["A", "B", "C", "D"]:
        lich.dat_lich(bs)
    assert lich.huy_lich("B") is True
    assert lich.huy_lich("D") is True
    assert lich.ds_lich == ["A", "C"]
    assert lich._lich_su.peek() == ("huy", "D", 2)

    assert lich.hoan_tac() == "D"
    assert lich.ds_lich == ["A", "C", "D"]
    assert lich._lam_lai.peek() == ("huy", "D", 2)
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C", "D"]
    assert lich._lam_lai.peek() == ("huy", "B", 1)
    assert lich._lich_su.peek() == ("dat", "D")


def test_lich_lam_lai_dat_va_huy_nhieu_buoc():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.dat_lich("C")
    assert lich.huy_lich("B") is True
    assert lich.ds_lich == ["A", "C"]
    assert lich._lich_su.size() == 4

    assert lich.hoan_tac() == "B"             # hoàn tác huỷ
    assert lich.ds_lich == ["A", "B", "C"]
    assert lich._lich_su.size() == 3
    assert lich._lam_lai.size() == 1
    assert lich._lam_lai.peek() == ("huy", "B", 1)

    assert lich.hoan_tac() == "C"             # hoàn tác đặt C
    assert lich.ds_lich == ["A", "B"]
    assert lich._lam_lai.size() == 2
    assert lich._lam_lai.peek() == ("dat", "C")

    assert lich.lam_lai() == "C"              # làm lại đặt C
    assert lich.ds_lich == ["A", "B", "C"]
    assert lich._lich_su.size() == 3
    assert lich._lich_su.peek() == ("dat", "C")
    assert lich._lam_lai.size() == 1
    assert lich._lam_lai.peek() == ("huy", "B", 1)

    assert lich.lam_lai() == "B"              # làm lại huỷ B
    assert lich.ds_lich == ["A", "C"]
    assert lich._lich_su.size() == 4
    assert lich._lich_su.peek() == ("huy", "B", 1)
    assert lich._lam_lai.size() == 0
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["A", "C"]
    assert lich._lich_su.size() == 4


def test_lich_lam_lai_nhieu_lan_lien_tiep():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == []
    assert lich._lam_lai.size() == 2

    assert lich.lam_lai() == "A"
    assert lich.ds_lich == ["A"]
    assert lich._lam_lai.size() == 1
    assert lich._lam_lai.peek() == ("dat", "B")
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "B"]
    assert lich._lam_lai.size() == 0
    assert lich._lich_su.size() == 2
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["A", "B"]


def test_lich_hoan_tac_lai_sau_khi_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "B"]
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A"]
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == []


def test_lich_thao_tac_moi_thanh_cong_xoa_lam_lai():
    # đặt lịch mới sau khi hoàn tác
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich._lam_lai.size() == 1
    lich.dat_lich("C")
    assert lich.ds_lich == ["A", "C"]
    assert lich._lam_lai.size() == 0          # ngăn xếp làm lại bị xoá sạch
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["A", "C"]

    # huỷ lịch thành công sau khi hoàn tác cũng xoá ngăn xếp làm lại
    lich2 = LichSac()
    lich2.dat_lich("A")
    lich2.dat_lich("B")
    assert lich2.hoan_tac() == "B"
    assert lich2._lam_lai.size() == 1
    assert lich2.huy_lich("A") is True
    assert lich2.ds_lich == []
    assert lich2._lam_lai.size() == 0
    assert lich2.lam_lai() is None
    assert lich2.ds_lich == []


def test_lich_thao_tac_khong_thanh_cong_khong_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich._lam_lai.size() == 1
    phai_bao_loi(ValueError, "Xe đã có lịch sạc", lambda: lich.dat_lich("A"))
    assert lich._lam_lai.size() == 1          # thao tác trùng không làm mất làm lại
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "B"]

    lich2 = LichSac()
    lich2.dat_lich("A")
    lich2.dat_lich("B")
    assert lich2.hoan_tac() == "B"
    assert lich2._lam_lai.size() == 1
    assert lich2.huy_lich("X") is False       # huỷ không thành công
    assert lich2._lam_lai.size() == 1
    assert lich2.lam_lai() == "B"
    assert lich2.ds_lich == ["A", "B"]


def test_lich_dat_lai_sau_khi_hoan_tac():
    lich = LichSac()
    lich.dat_lich("A")
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == []
    lich.dat_lich("A")                         # đã bị xoá khỏi lịch nên đặt lại được
    assert lich.ds_lich == ["A"]
    assert lich._lam_lai.size() == 0
    assert lich.lam_lai() is None
    assert lich._lich_su.size() == 1
    assert lich._lich_su.peek() == ("dat", "A")
