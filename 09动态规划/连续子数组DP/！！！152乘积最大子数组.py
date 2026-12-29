#1.定义dp数组
'''
max_dp[i]:必须以nums[i]结尾的连续子数组的最大乘积
min_dp[i]:必须以nums[i]结尾的连续子数组的最小乘积
'''

#2.状态转移方程（重点）
'''
1.从当前数字开始   nums[i]
2.之前最大乘积 * 当前数字  max_dp[i - 1] * nums[i]
3.之前最小乘积 * 当前数字 min_dp[i - 1] * nums[i]

max_dp[i] = max(
    nums[i],
    max_dp[i - 1] * nums[i],
    min_dp[i - 1] * nums[i]
)

min_dp[i] = min(
    nums[i],
    max_dp[i - 1] * nums[i],
    min_dp[i - 1] * nums[i]
)
'''

#3.初始化
'''
n = len(nums)

max_dp = [0] * n
min_dp = [0] * n
这里也不需要 n + 1，因为 max_dp[i] 和 min_dp[i] 都直接对应 nums[i]

max_dp[0] = nums[0]
min_dp[0] = nums[0]
'''

#4.遍历
#for i in range(1, n):

#5.返回  return max(max_dp)



class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n = len(nums)

        max_dp = [0] * n
        min_dp = [0] * n

        max_dp[0] = nums[0]
        min_dp[0] = nums[0]

        for  i in range(1, n):
            max_dp[i] = max(
                nums[i],
                max_dp[i - 1] * nums[i],
                min_dp[i - 1] * nums[i]
            )

            min_dp[i] = min(
                nums[i],
                max_dp[i - 1] * nums[i],
                min_dp[i - 1] * nums[i]
            )

        return max(max_dp)
if __name__ == '__main__':
    sol = Solution()

    print(sol.maxProduct([2, 3, -2, 4]))
    print(sol.maxProduct([-2, 3, -4]))
    print(sol.maxProduct([-2, 0, -1]))