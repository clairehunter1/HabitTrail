from datetime import datetime, timedelta
from habitrail.core import Habitrail


def test_add_and_list(tmp_path):
    h = Habitrail(tmp_path)
    now = datetime(2024, 8, 12, 7, 30, 11)
    h.add("read", note="2 pages", ts=now)
    items = h.list()
    assert items and items[0].habit == "read"


def test_streak(tmp_path):
    h = Habitrail(tmp_path)
    start = datetime.now() - timedelta(days=2)
    h.add("run", ts=start)
    h.add("run", ts=start + timedelta(days=1))
    h.add("run", ts=start + timedelta(days=2))
    assert h.streak("run") >= 1

