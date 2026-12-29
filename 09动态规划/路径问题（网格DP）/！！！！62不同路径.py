#1.定义dp数组 dp[i][j]表示从左上角走到第i行第j列的路径数量（i  j  都是从0开始）
#2.状态转移方程：dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
#3.初始化：
'''
for i in range(m):
    dp[i][] = 1

for j in range(n):
    dp[0][j] = 1
'''
#4.遍历顺序
'''
for i in range(1,m):
    for j in range(1,n):
        dp[i][j] = dp[i][j-1] + dp[i-1][j]
'''
#5.返回结果 dp[m - 1][n - 1]

class Solution:
    def uniquePaths(self, m, n):
        #1.dp[i][j]表示到达第i行  第j列的路径数
        dp = [[0]* n for _ in range(m)]  #定义二维数组

        #2.初始化
        for i in range(m):
            dp[i][0] = 1

        for j in range(n):
            dp[0][j] = 1

        #3.状态转移
        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = dp[i][j - 1] + dp[i - 1][j]

        return dp[m - 1][n - 1]

if __name__ == "__main__":
    sol = Solution()
    print(sol.uniquePaths(1,3))