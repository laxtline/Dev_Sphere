# PYDSA-098 — Longest common subsequence length
# CC0-1.0: original study-pack exercise
def solve(first, second):
    dp=[0]*(len(second)+1)
    for a in first:
        row=[0]
        for j,b in enumerate(second): row.append(dp[j]+1 if a==b else max(dp[j+1],row[-1]))
        dp=row
    return dp[-1]
