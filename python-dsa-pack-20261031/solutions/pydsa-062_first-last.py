# PYDSA-062 — First and last target positions
# CC0-1.0: original study-pack exercise
def solve(values, target):
    from bisect import bisect_left, bisect_right
    left = bisect_left(values,target)
    if left == len(values) or values[left] != target: return [-1,-1]
    return [left,bisect_right(values,target)-1]
