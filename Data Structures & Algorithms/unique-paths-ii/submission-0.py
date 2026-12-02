class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid):
        n = len(obstacleGrid[0])
        d = [1] + [0] * (n - 1)
        for row in obstacleGrid:
            for j in range(n):
                if row[j]:
                    d[j] = 0
                elif j:
                    d[j] += d[j - 1]
        return d[-1]