# PYDSA-084 — Height-balanced tree
# CC0-1.0: original study-pack exercise
def solve(tree):
    def height(node):
        if node is None: return 0
        left = height(node[1])
        if left < 0: return -1
        right = height(node[2])
        if right < 0 or abs(left-right)>1: return -1
        return 1+max(left,right)
    return height(tree)>=0
