# PYDSA-008 — Running balances
# CC0-1.0: original study-pack exercise
def solve(start, transactions):
    result = []
    for value in transactions:
        start += value
        result.append(start)
    return result
