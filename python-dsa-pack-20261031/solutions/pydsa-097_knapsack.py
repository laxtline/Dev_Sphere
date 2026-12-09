# PYDSA-097 — Zero-one knapsack
# CC0-1.0: original study-pack exercise
def solve(items, capacity):
    dp=[0]*(capacity+1)
    for weight,value in items:
        for limit in range(capacity,weight-1,-1): dp[limit]=max(dp[limit],dp[limit-weight]+value)
    return dp[capacity]
