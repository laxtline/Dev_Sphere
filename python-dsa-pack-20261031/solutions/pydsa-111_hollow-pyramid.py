# PYDSA-111 — Hollow centered pyramid
# CC0-1.0: original study-pack exercise
def solve(n):
    result=[]
    for i in range(1,n+1):
        if i==n: line='*'*(2*i-1)
        elif i==1: line='*'
        else: line='*'+' '*(2*i-3)+'*'
        result.append(' '*(n-i)+line)
    return result
