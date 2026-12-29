#1.定义dp数组  dp[j]表示从已经考虑过的数字中选取若干个，在总和不超过j的情况下，能凑出的最大和
#            如果dp[target] == target说明可以凑出目标值

#2.状态转移方程 dp[j] = max(dp[j],dp[j - num] + num)
#3.初始化  dp = [0] * (target + 1)
#4.遍历
'''
for num in nums:
    for j in range(target,num - 1,-1):
        dp[j] = max(dp[j],dp[j - num] + num)

for num in nums和下面这种写法是等价的
for i in range(len(nums)):
    num = nums[i]
'''
#5.返回结果 return dp[target] == target

class Solution:
    def canPartition(self,nums:list[int]) -> bool:
        #1.计算数组总和
        total = sum(nums)

        #2.总和为奇数，无法平分
        if total % 2 != 0:
            return False

        #3.背包容量 = 总和的一半
        target = total // 2

        #4.创建dp数组  dp[j]表示容量为j时能够凑出来的最大和
        dp = [0] * (target + 1)

        #5.遍历
        for num in nums:
            for j in range(target,num - 1,-1):
                dp[j] = max(dp[j],dp[j - num] + num)

        #返回结果
        return dp[target] == target
if __name__ == '__main__':
    sol = Solution()
    print(sol.canPartition([1,5,11,5]))
    print(sol.canPartition([1,3,2,5]))