class Solution:
    def coinChange(self, coins, amount):
        d = [0] + [float("inf")] * amount
        for i in range(1, amount + 1):
            for c in coins:
                if c <= i and d[i - c] + 1 < d[i]:
                    d[i] = d[i - c] + 1
        return -1 if d[amount] == float("inf") else d[amount]