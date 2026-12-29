class Solution:
    def search(self,nums:list[int],target:int) -> int:
        left = 0
        right = len(nums) #左闭右开区间
        while left < right:#无等于！！！因为left == right的时候，在【left,right)是无效的空间
            mid = (right + left) // 2
            if nums[mid] > target:
                right = mid  #依旧左闭右开
            elif nums[mid] <target:
                left = mid + 1
            else:
                return mid
        return -1
if __name__ == '__main__':
    input_nums = input("输入数组：")
    nums = list(map(int,input_nums.split()))
    target = int(input("输入目标值："))
    sol = Solution()
    res = sol.search(nums,target)
    print(res)