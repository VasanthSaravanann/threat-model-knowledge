FLOOR = 5
RECORDS = ([{"tenant": "a", "region": "eu", "amount": 10} for _ in range(6)]
           + [{"tenant": "b", "region": "us", "amount": 5} for _ in range(2)])
def export(rows, fields):
    if len(rows) < FLOOR:
        raise ValueError("selection below the reporting floor")
    lines = [",".join(fields)]
    for r in rows:
        lines.append(",".join(str(r.get(f, "")) for f in fields))
    return "\n".join(lines) + "\n"
def aggregate(rows, key):
    out = {}
    for r in rows:
        out[r[key]] = out.get(r[key], 0) + 1
    return {k: v for k, v in out.items() if v >= FLOOR}
