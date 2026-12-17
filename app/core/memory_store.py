categories: dict[int, dict] = {}
expenses: dict[int, dict] = {}

_counters = {"category": 0, "expense": 0}

def next_id(kind: str) -> int:
    """Return the next auto-incrementing id, like a SERIAL column in Postgres."""

    _counters[kind] += 1
    return _counters[kind]
