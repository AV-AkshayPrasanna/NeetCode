class Solution:
    def longestCommonSubsequence(self, text1, text2):
        d = [0] * (len(text2) + 1)
        for a in text1:
            p = 0
            for j, b in enumerate(text2):
                t = d[j + 1]
                d[j + 1] = p + 1 if a == b else max(d[j + 1], d[j])
                p = t
        return d[-1]