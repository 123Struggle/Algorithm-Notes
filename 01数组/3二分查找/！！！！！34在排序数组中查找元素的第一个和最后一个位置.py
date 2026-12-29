class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:

        # 找到第一个 >= x 的位置
        def binarySearch(x):
            left, right = 0, len(nums) - 1

            while left <= right:
                mid = (left + right) // 2

                if nums[mid] >= x:
                    right = mid - 1
                else:
                    left = mid + 1

            return left

        # 1. 找到第一个 >= target 的位置
        left = binarySearch(target)

        # 2. 找到第一个 >= target+1 的位置，再减1
        right = binarySearch(target + 1) - 1

        # 3. 判断目标是否存在
        if left > right:
            return [-1, -1]

        return [left, right]