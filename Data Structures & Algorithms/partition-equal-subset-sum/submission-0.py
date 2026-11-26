class Solution:
    def canPartition(self, nums):
        t = sum(nums)
        if t % 2:
            return False
        b = 1
        for x in nums:
            b |= b << x
        return b >> (t // 2) & 1 == 1