from typing import List
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #存放最终符合条件的三元组结果
        res = []
        #双指针前提需要进行排序
        nums.sort()
        n = len(nums)

        #固定a,第一个数nums[i]
        for i in range(n):
            #剪枝
            if nums[i] > 0:
                break
            #a去重
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            # [-4,-1,-1,0,1,2,]

            #定义左右指针
            left = i + 1
            right = n - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    res.append([nums[i], nums[left], nums[right]])

                    #b去重
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    #c去重
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1

                    left += 1
                    right -= 1
        return res


