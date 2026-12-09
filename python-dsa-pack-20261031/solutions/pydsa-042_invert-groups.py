# PYDSA-042 — Group keys by value
# CC0-1.0: original study-pack exercise
def solve(mapping):
    result = {}
    for key, value in mapping.items(): result.setdefault(value, []).append(key)
    return {value: sorted(keys) for value, keys in result.items()}
