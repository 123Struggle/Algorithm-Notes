"""
需要对比四数之和II，那道题是用哈希表解法
这个和三数之和思路一模一样,都是用双指针写法。
"""
from typing import List
class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        #第一步：数组排序
        nums.sort()
        n = len(nums)
        #结果
        res = []

        #第一层循环：固定nums[i]
        for i in range(n - 3):
            #去重
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            #剪枝1
            if nums[i] + nums[i + 1] + nums[i + 2] + nums[i + 3] > target:
                break

            if nums[i] + nums[-1] + nums[-2] + nums[-3] < target:
                continue

            #第二层循环：固定第二个数nums[j]
            for j in range(i + 1, n - 2):
                #去重
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                #剪枝1
                if nums[i] + nums[j] + nums[j + 1] + nums[j + 2] > target:
                    break
                #剪枝2
                if nums[i] + nums[j] + nums[-1] + nums[-2] < target:
                    continue

                #双指针
                left = j + 1
                right = n - 1
                remain = target - nums[i] - nums[j]
                while left < right:
                    two_sum = nums[left] + nums[right]
                    if two_sum < remain:
                        left += 1
                    elif two_sum > remain:
                        right -= 1
                    else:
                        res.append([nums[i], nums[j], nums[left], nums[right]])

                        #left指针去重
                        while left < right and nums[left] == nums[left + 1]:
                            left += 1
                        while left < right and nums[right] == nums[right - 1]:
                            right -= 1

                        left += 1
                        right -= 1
        return res

if __name__ == '__main__':
    input_str = input("请输入数组元素")
    #字符串分割
    nums = list(map(int, input_str.split()))
    target = int(input("请输入target: "))
    sol = Solution()
    ans = sol.fourSum(nums, target)
    print("四数之和结果",ans)