from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
import json


CONFIG_DIR = Path(".habitrail")
ENTRIES_DIR = CONFIG_DIR / "entries"


@dataclass
class Entry:
    timestamp: str
    habit: str
    note: str | None = None

    def to_dict(self) -> dict:
        return {"ts": self.timestamp, "habit": self.habit, "note": self.note}


class Habitrail:
    def __init__(self, root: Path | str = ".") -> None:
        self.root = Path(root)
        self.config_dir = self.root / CONFIG_DIR
        self.entries_dir = self.root / ENTRIES_DIR

    def init(self) -> None:
        self.config_dir.mkdir(parents=True, exist_ok=True)
        self.entries_dir.mkdir(parents=True, exist_ok=True)

    def add(self, habit: str, note: str | None = None, ts: datetime | None = None) -> Path:
        self.init()
        when = ts or datetime.now()
        entry = Entry(timestamp=when.isoformat(timespec="seconds"), habit=habit, note=note)
        day = when.strftime("%Y-%m-%d")
        path = self.entries_dir / f"{day}.jsonl"
        with path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry.to_dict(), ensure_ascii=False) + "\n")
        return path

    def list(self, day: str | None = None) -> list[Entry]:
        self.init()
        results: list[Entry] = []
        if day:
            paths = [self.entries_dir / f"{day}.jsonl"]
        else:
            paths = sorted(self.entries_dir.glob("*.jsonl"))
        for p in paths:
            if not p.exists():
                continue
            with p.open("r", encoding="utf-8") as f:
                for line in f:
                    try:
                        obj = json.loads(line)
                        results.append(Entry(timestamp=obj["ts"], habit=obj["habit"], note=obj.get("note")))
                    except Exception:
                        # Skip malformed lines but continue reading
                        continue
        return results

    def streak(self, habit: str) -> int:
        """Return current streak (consecutive days ending today) for habit."""
        self.init()
        days = sorted({p.stem for p in self.entries_dir.glob("*.jsonl")})
        if not days:
            return 0
        # Build a set of days where the habit appears
        present: set[str] = set()
        for day in days:
            for e in self.list(day=day):
                if e.habit == habit:
                    present.add(day)
                    break
        # Count backwards from today
        from datetime import date, timedelta
        today = date.today()
        streak = 0
        i = 0
        # Allow streak even if there is no entry for future dates
        while True:
            d = (today - timedelta(days=i)).strftime("%Y-%m-%d")
            if d in present:
                streak += 1
                i += 1
            else:
                break
        return streak
