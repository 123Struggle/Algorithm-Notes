"""
1.暴力写法
第一个循环主要用于遍历
第二个循环主要用于进行移动数组

注意点：输出写法:nums[:res]  表示从0到res截止数组
"""

def removeElement(nums:list[int],val:int) -> int:
    i = 0
    n = len(nums)
    while i < n:
        if nums[i] == val:
            for j in range(i,n - 1):
                nums[j] = nums[j + 1]
            n -= 1
        else:
            i += 1
    return n

if __name__ == '__main__':
    nums_str = input()
    nums = list(map(int,nums_str.split()))
    val = int(input())
    res = removeElement(nums,val)
    print("新长度： ",res)
    print(f"数组前{res}个元素：{nums[:res]}")
