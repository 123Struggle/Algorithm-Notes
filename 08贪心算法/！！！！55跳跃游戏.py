#不用关心具体怎么跳，只需要维护目前能够到达的最远位置。

class Solution:
    def canJump(self,nums:list[int]) -> bool:
        cover = 0
        for i in range(len(nums)):
            if i > cover:
                return False


            cover = max(cover,nums[i] + i)

            if cover >= len(nums) - 1:
                return True

        return True