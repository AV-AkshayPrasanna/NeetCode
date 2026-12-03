class Solution:
    def minPathSum(self, grid):
        n = len(grid[0])
        d = [float("inf")] * n
        d[0] = 0
        for row in grid:
            for j in range(n):
                d[j] = min(d[j], d[j - 1] if j else float("inf")) + row[j]
        return d[-1]