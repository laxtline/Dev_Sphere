# PYDSA-049 — Count subarrays with a target sum
# CC0-1.0: original study-pack exercise
def solve(values, target):
    counts, prefix, answer = {0:1}, 0, 0
    for value in values:
        prefix += value
        answer += counts.get(prefix-target,0)
        counts[prefix] = counts.get(prefix,0)+1
    return answer
