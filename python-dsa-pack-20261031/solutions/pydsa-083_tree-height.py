# PYDSA-083 — Height in nodes
# CC0-1.0: original study-pack exercise
def solve(tree):
    if tree is None: return 0
    return 1+max(solve(tree[1]),solve(tree[2]))
