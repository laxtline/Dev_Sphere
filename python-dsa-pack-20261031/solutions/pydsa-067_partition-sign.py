# PYDSA-067 — Three-way sign partition
# CC0-1.0: original study-pack exercise
def solve(values):
    return [x for x in values if x < 0]+[x for x in values if x == 0]+[x for x in values if x > 0]
