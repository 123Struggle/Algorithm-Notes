class Solution:
    def minSubArrayLen(self,target:int,nums:list[int]) -> int:
        n = len(nums)
        min_len = float('inf') #设置为无穷大
        left = 0
        cur_sum = 0

        for right in range(n):
            cur_sum += nums[right]
            #当窗口总和满足条件，收缩左边界
            while cur_sum >= target:
                window_len = right - left + 1
                min_len = min(min_len, window_len)
                cur_sum -= nums[left]
                left += 1
        if min_len != float('inf'):
            return min_len
        else:
            return 0

if __name__ == "__main__":
    sol = Solution()
    print(sol.minSubArrayLen(7, [2,3,1,2,4,3])) #输出2
