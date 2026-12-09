# PYDSA-052 — Squares from a generator
# CC0-1.0: original study-pack exercise
def solve(n):
    def squares():
        for i in range(n): yield i*i
    return list(squares())
