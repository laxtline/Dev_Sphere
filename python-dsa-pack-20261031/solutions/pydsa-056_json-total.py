# PYDSA-056 — Read JSON order totals
# CC0-1.0: original study-pack exercise
def solve(text):
    import json
    return sum(row['quantity'] * row['price'] for row in json.loads(text))
