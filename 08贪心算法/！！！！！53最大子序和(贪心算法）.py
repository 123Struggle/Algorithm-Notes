


class  Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        result = nums[0]
        sum = 0
        for i in nums:
            sum += i
            result = max(sum, result)
            if sum < 0:
                sum = 0

        return result