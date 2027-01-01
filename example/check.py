"""Simulated file mover. Everything is in memory; no real files are touched.

Run: python3 check.py
"""

FILES = {
    "A": {"path": "Desktop/Screenshot.png", "to": "Pictures", "mb": 2, "modified": "2026-12-01"},
    "B": {"path": "Downloads/Screenshot.png", "to": "Pictures", "mb": 3, "modified": "2026-12-20"},
    "C": {"path": "Desktop/invoice.pdf", "to": "Documents", "mb": 1, "modified": "2026-12-05"},
}


def destination(key):
    item = FILES[key]
    return item["to"] + "/" + item["path"].rsplit("/", 1)[-1]


class Mover:
    def __init__(self, locked=()):
        self.moved = set()
        self.locked = set(locked)

    def preview(self, selection):
        """Count and total size of selected files not yet moved. Changes nothing."""
        jobs = set(selection) - self.moved
        return {"count": len(jobs), "mb": sum(FILES[k]["mb"] for k in jobs)}

    def move(self, selection):
        """Return the files moved and, for each file left behind, the reason."""
        jobs = set(selection) - self.moved
        moved, stayed = [], {}
        for key in sorted(jobs):
            rivals = (jobs | self.moved) - {key}
            if any(destination(key) == destination(r) for r in rivals):
                stayed[key] = "name conflict"
            elif key in self.locked:
                stayed[key] = "locked"
            else:
                moved.append(key)
        self.moved.update(moved)
        return {"moved": moved, "stayed": stayed}


def expect(label, actual, wanted):
    if actual != wanted:
        raise SystemExit(f"FAIL  {label}\n  wanted {wanted}\n  got    {actual}")
    print(f"ok    {label}")


if __name__ == "__main__":
    m = Mover(locked="C")
    expect("1 preview A+B shows 2 files, 5 MB", m.preview("AB"), {"count": 2, "mb": 5})
    expect("1 preview moved nothing", m.moved, set())
    expect("1 A+B: neither moves", m.move("AB"),
           {"moved": [], "stayed": {"A": "name conflict", "B": "name conflict"}})
    expect("2 A+C: A moves, C stays with a reason", m.move("AC"),
           {"moved": ["A"], "stayed": {"C": "locked"}})
    expect("3 retry while C is locked", m.move("C"), {"moved": [], "stayed": {"C": "locked"}})
    m.locked.clear()
    expect("4 C moves once unlocked", m.move("C"), {"moved": ["C"], "stayed": {}})
    expect("5 repeat moves nothing", m.move("AC"), {"moved": [], "stayed": {}})
    expect("6 B cannot replace A later", m.move("B"),
           {"moved": [], "stayed": {"B": "name conflict"}})
