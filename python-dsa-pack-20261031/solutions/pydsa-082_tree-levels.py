# PYDSA-082 — Binary tree levels
# CC0-1.0: original study-pack exercise
def solve(tree):
    from collections import deque
    if tree is None: return []
    queue, result = deque([tree]), []
    while queue:
        level = []
        for _ in range(len(queue)):
            value,left,right = queue.popleft(); level.append(value)
            if left is not None: queue.append(left)
            if right is not None: queue.append(right)
        result.append(level)
    return result
