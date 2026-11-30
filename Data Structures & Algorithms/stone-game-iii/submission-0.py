class Solution:
    def stoneGameIII(self, stoneValue):
        n = len(stoneValue)
        d = [0] * (n + 3)
        for i in range(n - 1, -1, -1):
            s = 0
            b = -float("inf")
            for k in range(3):
                if i + k < n:
                    s += stoneValue[i + k]
                    b = max(b, s - d[i + k + 1])
            d[i] = b
        if d[0] > 0:
            return "Alice"
        if d[0] < 0:
            return "Bob"
        return "Tie"