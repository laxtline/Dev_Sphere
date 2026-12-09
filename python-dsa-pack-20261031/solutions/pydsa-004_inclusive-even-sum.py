# PYDSA-004 — Sum even integers in a range
# CC0-1.0: original study-pack exercise
def solve(low, high):
    first = low + low % 2
    count = max(0, (high - first) // 2 + 1)
    return count * (2 * first + 2 * (count - 1)) // 2
