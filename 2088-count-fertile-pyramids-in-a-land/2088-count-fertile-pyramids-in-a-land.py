
class Solution(object):
    def countPyramids(self, grid):
        m = len(grid)
        n = len(grid[0])

        ans = 0

        # Downward pyramids
        dp = [[0] * n for _ in range(m)]

        for i in range(m - 1, -1, -1):
            for j in range(n):
                if grid[i][j] == 1:
                    dp[i][j] = 1

                    if i + 1 < m and 0 < j < n - 1:
                        dp[i][j] += min(
                            dp[i+1][j-1],
                            dp[i+1][j],
                            dp[i+1][j+1]
                        )

                    ans += dp[i][j] - 1

        # Inverse pyramids
        dp = [[0] * n for _ in range(m)]

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    dp[i][j] = 1

                    if i > 0 and 0 < j < n - 1:
                        dp[i][j] += min(
                            dp[i-1][j-1],
                            dp[i-1][j],
                            dp[i-1][j+1]
                        )

                    ans += dp[i][j] - 1

        return ans
