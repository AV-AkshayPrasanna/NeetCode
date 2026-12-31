class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        start, end = newInterval

        for s, e in intervals:
            if e < start:
                res.append([s, e])
            elif s > end:
                res.append([start, end])
                start, end = s, e
            else:
                start = min(start, s)
                end = max(end, e)

        res.append([start, end])
        return res