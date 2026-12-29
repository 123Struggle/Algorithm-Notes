'''
1.从右往左找到第一个i 比  i+1 小的数字
2.从右往左找到第一个比nums[i]大的数，并且反转i 和 j
3.将i后面的数字都要进行反转
'''

class Solution:
    def nextPermutation(self,nums:list[int]):
        n = len(nums)

        #1.从右往左找到第一个相邻升序对
        i = n - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i  -= 1

        #2.从右往左找到第一个比nums[i]大的数
        if i >= 0:
            j  = n - 1
            while nums[j] <= nums[i]:
                j -= 1

            #交换两个元素
            nums[i],nums[j] = nums[j],nums[i]

        #3.双指针反转后缀(i后面的数字都要进行反转)
        left = i + 1
        right = n - 1
        while left < right:
            nums[left],nums[right] = nums[right],nums[left]
            left += 1
            right -= 1
if __name__ == '__main__':
    nums = [1,5,3,6,4]
    solution = Solution()
    solution.nextPermutation(nums)
    print(nums)