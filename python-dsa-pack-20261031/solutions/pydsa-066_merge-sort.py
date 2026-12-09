# PYDSA-066 — Merge sort
# CC0-1.0: original study-pack exercise
def solve(values):
    if len(values) <= 1: return list(values)
    mid = len(values)//2
    left, right = solve(values[:mid]), solve(values[mid:])
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]: result.append(left[i]); i += 1
        else: result.append(right[j]); j += 1
    return result + left[i:] + right[j:]
