from bisect import bisect_left

class Solution:
    def lengthOfLIS(self, nums):
        a = []
        for x in nums:
            i = bisect_left(a, x)
            if i == len(a):
                a.append(x)
            else:
                a[i] = x
        return len(a)