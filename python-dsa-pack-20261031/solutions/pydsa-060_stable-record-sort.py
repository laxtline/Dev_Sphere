# PYDSA-060 — Sort records with a key
# CC0-1.0: original study-pack exercise
def solve(records):
    return sorted(records, key=lambda row: -row['score'])
