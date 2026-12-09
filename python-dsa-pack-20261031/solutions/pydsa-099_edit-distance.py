# PYDSA-099 — Unit-cost edit distance
# CC0-1.0: original study-pack exercise
def solve(first, second):
    dp=list(range(len(second)+1))
    for i,a in enumerate(first,1):
        row=[i]
        for j,b in enumerate(second,1):
            row.append(dp[j-1] if a==b else 1+min(dp[j-1],dp[j],row[-1]))
        dp=row
    return dp[-1]
