# PYDSA-115 — Continuous number triangle
# CC0-1.0: original study-pack exercise
def solve(n):
    result=[]; value=1
    for width in range(1,n+1):
        result.append(' '.join(str(x) for x in range(value,value+width)))
        value+=width
    return result
