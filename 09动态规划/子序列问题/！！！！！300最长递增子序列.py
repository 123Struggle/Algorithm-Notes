#1.定义dp数组 dp[i]表示必须以nums[i]结尾的最长严格递增子序列的长度
#2.状态转移方程 dp[i] = max(dp[i],dp[j] + 1),其中nums[j] < nums[i] and 0 <= j < i
#3.初始化 dp = [1] * len(nums)
#4.遍历顺序
'''
外层 i：计算以哪个数字结尾的最长递增子序列。
内层 j：检查当前数字前面的所有数字，看看能不能接在它们后面。
for i in range(1,n):
    for j in range(i):
        if nums[j] <  nums[i]:
            dp[i] = max(dp[i],dp[j] + 1)
'''
#5.返回结果  return max(dp)

class Solution:
    def lengthOfLIS(self,nums:list[int]) -> int:
        n = len(nums)

        #1.dp[i]表示以nums[i]结尾的 最长严格递增子序列的长度
        dp = [1] * n

        #2.遍历当前数字
        for i in range(1,n):
            #3.遍历当前数字前面的所有数字
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i],dp[j] + 1)
        #4.最长序列不一定以最后一个数字结尾

        return max(dp)

if __name__ == '__main__':
    nums = [1,4,3,2,1]
    print(Solution().lengthOfLIS(nums))
