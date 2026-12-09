# PYDSA-061 — First position not below target
# CC0-1.0: original study-pack exercise
def solve(values, target):
    low, high = 0, len(values)
    while low < high:
        middle = (low+high)//2
        if values[middle] < target: low = middle+1
        else: high = middle
    return low
