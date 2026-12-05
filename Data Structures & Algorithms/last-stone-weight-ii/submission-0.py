class Solution:
    def lastStoneWeightII(self, stones):
        t = sum(stones)
        b = 1
        for x in stones:
            b |= b << x
        for s in range(t // 2, -1, -1):
            if b >> s & 1:
                return t - 2 * s