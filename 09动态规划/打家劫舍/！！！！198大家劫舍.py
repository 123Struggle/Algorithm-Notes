#1.dp【i】表示考虑第0间——第i间房屋时，最多能够偷到多少钱
#2.状态转移方程：dp[i] = max(dp[i - 1],dp[i - 2] + nums[i])
#3.初始化：dp[0] = nums[0]   dp[1] = max(nums[0],nums[1])
#4.遍历顺序：从左往右
#5.返回结果：return dp[n - 1]
class Solution:
    def rob(self,nums:list[int]) -> list[int]:
        n = len(nums)

        #1.只有一间房屋
        if n==1:
            return nums[0]

        #dp[i]表示目前最大收益(记住是前n + 1间)
        dp = [0] * n

        #初始化
        dp[0] = nums[0]
        dp[1] = max(nums[0],nums[1])

        #遍历
        for i in range(2,n):
            #状态转移方程：不偷当前屋 vs 偷当前屋
            dp[i] = max(dp[i-1],dp[i-2]+nums[i])

        return dp[n-1]

if __name__=='__main__':
    sol = Solution()
    print(sol.rob([2,2,1]))