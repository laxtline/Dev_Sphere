# PYDSA-100 — Strictly increasing subsequence length
# CC0-1.0: original study-pack exercise
def solve(values):
    from bisect import bisect_left
    tails=[]
    for value in values:
        i=bisect_left(tails,value)
        if i==len(tails): tails.append(value)
        else: tails[i]=value
    return len(tails)
