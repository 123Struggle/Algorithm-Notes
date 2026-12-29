#1.定义dp数组 dp[i][j]表示从左上角走到第i行第j列的最小路径长度（i  j  都是从0开始）
#2.状态转移方程：dp[i][j] = min(dp[i - 1][j], dp[i][j - 1])+grid[i][j]
#3.初始化：
'''
for i in range(m):
    dp[i][0] = dp[i - 1][0] + grid[i][0]

for j in range(n):
    dp[0][j] = dp[0][j - 1] + grid[0][j]

dp[0][0] = grid[0][0]

'''
#4.遍历顺序
'''
for i in range(1,m):
    for j in range(1,n):
        dp[i][j] = min(dp[i][j-1],dp[i-1][j]) + grid[i][j]
'''
#5.返回结果 dp[m - 1][n - 1]

class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        dp = [[0] * n for _ in range(m)]
        dp[0][0] = grid[0][0]
        for i in range(1,m):
            dp[i][0] = dp[i - 1][0] + grid[i][0]

        for j in range(1,n):
            dp[0][j] = dp[0][j - 1] + grid[0][j]

        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = min(dp[i][j - 1], dp[i - 1][j]) + grid[i][j]

        return dp[m-1][n-1]