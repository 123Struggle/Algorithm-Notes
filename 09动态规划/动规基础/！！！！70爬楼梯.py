class Solution:
    def climbStairs(self, n: int) -> int:
        #1.只有一层或者二层
        if  n <= 2:
            return n

        #2.创建dp数组
        #dp[i]表示爬到第i层楼梯有多少种方法
        dp = [0] * (n + 1)

        #3.初始化
        dp[1] = 1
        dp[2] = 2

        #4.状态转移
        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]

        return dp[n]

if __name__ == '__main__':
    sol = Solution()
    print(sol.climbStairs(5))
