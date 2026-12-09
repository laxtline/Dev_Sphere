# PYDSA-073 — Postfix integer calculation
# CC0-1.0: original study-pack exercise
def solve(tokens):
    stack = []
    for token in tokens:
        if token in ('+','-','*'):
            right, left = stack.pop(), stack.pop()
            stack.append(left+right if token=='+' else left-right if token=='-' else left*right)
        else: stack.append(int(token))
    return stack[0]
