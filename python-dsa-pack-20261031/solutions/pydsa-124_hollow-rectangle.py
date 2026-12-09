# PYDSA-124 — Hollow star rectangle
# CC0-1.0: original study-pack exercise
def solve(rows, columns):
    if not rows or not columns: return []
    return [''.join('*' if r in (0,rows-1) or c in (0,columns-1) else ' ' for c in range(columns)) for r in range(rows)]
