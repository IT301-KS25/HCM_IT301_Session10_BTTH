"""Đo thời gian move_all_to_backup: bản AI ban đầu và bản đã sửa. Chạy: python do_thoi_gian.py"""
import timeit
from collections import deque

from ai_phong_thi import move_all_to_backup
from phong_thi import ExamRoom

SIZES = [25000, 50000, 100000]
REPEAT = 3


def move_all_ai(room):
    """Bản AI ban đầu, chép nguyên để so sánh."""
    queue = list(room.waiting)
    moved = []
    while queue:
        moved.append(queue.pop(0))
    room.waiting.clear()
    return moved


def make_room(n):
    """Dựng phòng có n thí sinh trong hàng chờ (không tính giờ)."""
    room = ExamRoom(capacity=2)
    room.waiting = deque("HV" + str(i) for i in range(n))
    return room


def measure(func, n):
    """Thời gian (ms) tốt nhất trong REPEAT lần; mỗi lần dựng phòng mới ngoài phần tính giờ."""
    best = None
    for _ in range(REPEAT):
        room = make_room(n)
        ms = timeit.timeit(lambda: func(room), number=1) * 1000
        if best is None or ms < best:
            best = ms
    return best


print("n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ")
last_ai = None
last_fixed = None
for n in SIZES:
    ms_ai = measure(move_all_ai, n)
    ms_fixed = measure(move_all_to_backup, n)
    ratio_ai = "-" if last_ai is None else f"{ms_ai / last_ai:.1f}"
    ratio_fixed = "-" if last_fixed is None else f"{ms_fixed / last_fixed:.1f}"
    print(f"{n} | {ms_ai:.1f} | {ratio_ai} | {ms_fixed:.2f} | {ratio_fixed}")
    last_ai = ms_ai
    last_fixed = ms_fixed
