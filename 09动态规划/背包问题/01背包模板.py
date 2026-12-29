#要求：每件物品最多选一次，背包总重量不能超过v   求最大值

#1.定义DP：dp[j] 在当前已经考虑的物品中，背包容量为j时，能装下的最大价值
#2.状态转移方程(选vs不选)： dp[j] = max(dp[j],dp[j - weight] + value)
#3.初始化  dp = [0] * (capacity + 1)
#4.遍历顺序（重点）
'''
for i in range(len(weights)):
    for j in range(capacity,weights[i] - 1,-1):
        dp[j] = max(dp[j],dp[j - weight] + value)

外层：遍历每件物品
内层：遍历背包容量

重要：：：01背包使用一维DP时，容量必须倒序遍历
'''
#5.返回结果：return dp[capacity]

class Solution:
    def knapsack(self, weights, values, capacity):
        # 1. dp[j]表示容量为j时的最大价值
        dp = [0] * (capacity + 1)

        # 2. 遍历每件物品
        for i in range(len(weights)):

            # 3. 倒序遍历背包容量
            for j in range(capacity, weights[i] - 1, -1):

                # 4. 不选 vs 选
                dp[j] = max(
                    dp[j],
                    dp[j - weights[i]] + values[i]
                )

        return dp[capacity]


if __name__ == '__main__':
    sol = Solution()

    weights = [1, 3, 4]
    values = [15, 20, 30]
    capacity = 4

    print(sol.knapsack(weights, values, capacity))