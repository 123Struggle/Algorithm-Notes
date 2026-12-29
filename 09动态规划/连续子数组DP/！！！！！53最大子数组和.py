#子数组/子串必须连续    子序列可以不连续

#定义数组：dp【i】表示以nums[i]结尾的连续子数组的最大和
#状态转移方程：dp[i] = max(dp[i - 1] + nums[i],nums[i])  //nums[i]这个点要注意
#初始化：dp = [0] * len(nums)
#        dp[0] = nums[0]

#遍历：
'''
for i in range(1,n):
    dp[i] = max(dp[i],dp[i-1]+nums[i])
'''

#返回值：return max(dp)

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [0] * (n)
        dp[0] = nums[0]

        for i in range(1, n):
            dp[i] = max(nums[i], dp[i - 1] + nums[i])

        return max(dp)