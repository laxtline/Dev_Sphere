# PYDSA-096 — Fewest reusable coins
# CC0-1.0: original study-pack exercise
def solve(coins, amount):
    dp=[0]+[amount+1]*amount
    for total in range(1,amount+1):
        for coin in coins:
            if coin<=total: dp[total]=min(dp[total],dp[total-coin]+1)
    return dp[amount] if dp[amount]<=amount else -1
