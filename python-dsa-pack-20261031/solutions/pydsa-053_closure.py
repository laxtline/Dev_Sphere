# PYDSA-053 — A closure accumulator
# CC0-1.0: original study-pack exercise
def solve(initial, deltas):
    total = initial
    def update(delta):
        nonlocal total
        total += delta
        return total
    return [update(delta) for delta in deltas]
