# PYDSA-071 — Balanced bracket text
# CC0-1.0: original study-pack exercise
def solve(text):
    stack, pairs = [], {')':'(',']':'[','}':'{'}
    for c in text:
        if c in '([{': stack.append(c)
        elif not stack or stack.pop() != pairs[c]: return False
    return not stack
