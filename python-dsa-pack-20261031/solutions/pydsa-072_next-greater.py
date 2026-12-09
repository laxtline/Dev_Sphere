# PYDSA-072 — Next strictly greater value
# CC0-1.0: original study-pack exercise
def solve(values):
    stack, answer = [], [None]*len(values)
    for i, value in enumerate(values):
        while stack and values[stack[-1]] < value: answer[stack.pop()] = value
        stack.append(i)
    return answer
