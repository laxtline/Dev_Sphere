# PYDSA-085 — Strict binary search tree
# CC0-1.0: original study-pack exercise
def solve(tree):
    def valid(node, low, high):
        if node is None: return True
        value,left,right = node
        if low is not None and value <= low: return False
        if high is not None and value >= high: return False
        return valid(left,low,value) and valid(right,value,high)
    return valid(tree,None,None)
