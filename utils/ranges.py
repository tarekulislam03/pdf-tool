def parse_ranges(expr: str, total_pages: int):
    """
    expr like '1-3,5,7-' (1-based). Returns zero-based page indices.
    7- means page 7 to end. Single '4' means page 4 only.
    """
    indices = set()
    if not expr.strip():
        return []
    parts = [p.strip() for p in expr.split(",")]
    for p in parts:
        if "-" in p:
            start, end = p.split("-", 1)
            s = int(start)
            e = total_pages if end == "" else int(end)
            if s < 1 or e < s or e > total_pages:
                raise ValueError(f"Invalid range: {p}")
            indices.update(range(s-1, e))
        else:
            i = int(p)
            if i < 1 or i > total_pages:
                raise ValueError(f"Invalid page: {p}")
            indices.add(i-1)
    return sorted(indices)
