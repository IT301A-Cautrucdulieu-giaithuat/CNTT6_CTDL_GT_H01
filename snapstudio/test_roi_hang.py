"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục snapstudio: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_cap_doi_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("DC-01")
    q.enqueue("DC-02")
    q.enqueue("DC-03")
    
    assert q.roi_hang("DC-03") is True
    q.enqueue("DC-04")


def test_roi_cap_doi_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("DC-01")
    q.enqueue("DC-02")
    q.enqueue("DC-03")
    assert q.roi_hang("DC-03") is True
    q.enqueue("DC-04")
    assert q.to_list() == ["DC-01", "DC-02", "DC-04"]
