class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        from functools import lru_cache

        m, n = len(matrix), len(matrix[0])
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        @lru_cache(None)
        def dfs(i, j):
            ans = 1

            for dx, dy in dirs:
                x, y = i + dx, j + dy

                if 0 <= x < m and 0 <= y < n and matrix[x][y] > matrix[i][j]:
                    ans = max(ans, 1 + dfs(x, y))

            return ans

        return max(dfs(i, j) for i in range(m) for j in range(n))