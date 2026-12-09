# PYDSA-038 — Products excluding each position
# CC0-1.0: original study-pack exercise
def solve(values):
    result, prefix = [1] * len(values), 1
    for i, value in enumerate(values):
        result[i] = prefix
        prefix *= value
    suffix = 1
    for i in range(len(values)-1,-1,-1):
        result[i] *= suffix
        suffix *= values[i]
    return result
