# PYDSA-081 — Binary tree inorder
# CC0-1.0: original study-pack exercise
def solve(tree):
    if tree is None: return []
    return solve(tree[1])+[tree[0]]+solve(tree[2])
