from __future__ import annotations

import argparse
from datetime import datetime
from .core import Habitrail


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="habitrail", description="Simple habit tracker (plain text)")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_add = sub.add_parser("add", help="Add habit entry")
    p_add.add_argument("habit")
    p_add.add_argument("--note")

    p_list = sub.add_parser("list", help="List entries")
    p_list.add_argument("--day", help="YYYY-MM-DD")

    p_streak = sub.add_parser("streak", help="Current streak for a habit")
    p_streak.add_argument("habit")

    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    h = Habitrail()

    if args.cmd == "add":
        path = h.add(args.habit, note=args.note, ts=datetime.now())
        print(f"added -> {path}")
        return 0
    if args.cmd == "list":
        items = h.list(day=args.day)
        for e in items:
            note = f" ({e.note})" if e.note else ""
            print(f"{e.timestamp} - {e.habit}{note}")
        return 0
    if args.cmd == "streak":
        print(h.streak(args.habit))
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
