

# from typing import List
class Solution:
    def search(self,nums:list[int],target:int) -> int:
        left,right = 0,len(nums) - 1  #左闭右闭区间
        while  left <= right:#  有等于！！！
            mid = left + (right - left) // 2    #记住： //向下取整   /是浮点数
            if nums[mid] > target:
                right = mid - 1
            elif nums[mid] <target:
                left = mid + 1
            else:
                return mid
        return -1

if __name__ == '__main__':
    input_nums = input("请输入升序数组：")   #输入的是字符串
    nums = list(map(int,input_nums.split()))  #记住：map，可以把字符串转变为数组
    target = int(input("请输入要查找的目标数字："))
    sol = Solution()
    res = sol.search(nums,target)
    if res == -1:
        print(f"数字{target}不在数组中")
    else:
        print(f"数字{target}的下标是:{res}")
