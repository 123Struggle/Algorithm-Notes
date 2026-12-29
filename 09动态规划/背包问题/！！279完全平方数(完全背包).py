#1.定义 dp 01数组  dp[j] 表示凑出整数 j 所需要的最少完全平方数数量。
#2.推导状态转移方程 dp[j] = min(dp[j],dp[j - num] + 1)
#3.初始化
'''
dp = [float('inf')] * (n + 1)
dp[0] = 0
'''
#4.遍历
'''
for i in range(1, int(n ** 0.5) + 1):
    num = i * i

    for j in range(num, n + 1):
        dp[j] = min(dp[j], dp[j - num] + 1)
'''
#5.返回  return dp[n]
class Solution:
    def numSquares(self,n:int) -> int:
        #1. dp[j] 表示凑出 j 所需的最少完全平方数个数
        dp  = [float('inf')] * (n + 1)
        dp[0] = 0

        #2.遍历所有不超过n的完全平方数
        for i in range(1,int(n ** 0.5) + 1):
            num = i * i

            for j in range(num,n + 1):
                dp[j] = min(dp[j], dp[j - num] + 1)

        return dp[n]

if __name__ == '__main__':
    sol = Solution()

    print(sol.numSquares(12))
    print(sol.numSquares(13))
