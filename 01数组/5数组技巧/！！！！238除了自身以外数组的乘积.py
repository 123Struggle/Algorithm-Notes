class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = [1] * n

        # 1. 计算每个位置左边所有元素的乘积
        left = 1
        for i in range(n):
            res[i] = left
            left *= nums[i]

        # 2. 计算右边所有元素的乘积
        right = 1
        for i in range(n - 1, -1, -1):
            res[i] *= right
            right *= nums[i]

        return res