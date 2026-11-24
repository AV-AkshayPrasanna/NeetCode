class Solution:
    def wordBreak(self, s, wordDict):
        w = set(wordDict)
        d = [True] + [False] * len(s)
        for i in range(1, len(s) + 1):
            for j in range(max(0, i - 20), i):
                if d[j] and s[j:i] in w:
                    d[i] = True
                    break
        return d[-1]