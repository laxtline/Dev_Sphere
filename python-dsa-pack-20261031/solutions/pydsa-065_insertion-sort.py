# PYDSA-065 — Insertion sort
# CC0-1.0: original study-pack exercise
def solve(values):
    result = list(values)
    for i in range(1,len(result)):
        value, j = result[i], i-1
        while j >= 0 and result[j] > value:
            result[j+1] = result[j]
            j -= 1
        result[j+1] = value
    return result
