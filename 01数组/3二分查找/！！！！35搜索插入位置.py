#二分查找——————左闭右闭
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        # 1. 初始化左右边界
        left = 0
        right = len(nums) - 1

        # 2. 二分查找
        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            elif nums[mid] < target:
                left = mid + 1

            else:
                right = mid - 1

        # 3. 没找到，返回插入位置
        return left


#二分查找——————左闭右开
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums)  #1处

        while left < right:  #2处
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            elif nums[mid] < target:
                left = mid + 1

            else:
                right = mid  #3处

        return left
