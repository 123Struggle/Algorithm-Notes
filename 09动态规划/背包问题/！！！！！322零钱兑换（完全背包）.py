#1.dp定义：dp[j]表示凑出金额j所需的最少硬币数量

#2.状态转移；dp[j] = min(dp[j],dp[j - coin] + 1)

#3.初始化（重要）：dp = [float('inf')]*(amount + 1) dp[0] = 0

#4.确定遍历顺序
'''
for coin in coins:
    for j in range(coin,amount + 1):
        dp[j] = min(dp[j],dp[j - coin] + 1)
'''

#5.返回：return dp[amount]
'''
if dp[amount] == float("inf"):
    return -1
'''
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        #1.创建dp数组与初始化
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0

        #2.遍历每种硬币
        for coin in coins:
            #3.正序遍历（完全背包）
            for j in range(coin,amount + 1):
                dp[j] = min(dp[j],dp[j - coin] + 1)

        if dp[amount] == float("inf"):
            return -1
        return dp[amount]
if __name__ == '__main__':
    sol = Solution()

    print(sol.coinChange([1, 2, 5], 11))
    print(sol.coinChange([2], 3))