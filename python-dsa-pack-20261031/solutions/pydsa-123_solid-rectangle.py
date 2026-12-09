# PYDSA-123 — Solid star rectangle
# CC0-1.0: original study-pack exercise
def solve(rows, columns):
    return ['*'*columns for _ in range(rows)] if rows and columns else []
