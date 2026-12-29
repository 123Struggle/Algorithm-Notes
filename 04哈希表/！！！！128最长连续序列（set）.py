def longestConsecutive(nums:list[int]) -> int:
    #1.转换成哈希集合，方便快速查找
    nums_set = set(nums)

    #2.记录最长连续序列的长度
    res = 0

    #3.遍历集合中的每个数字
    for  num in nums_set:
        #只有当前数字是连续序列的起点
        #才开始向后查找
        if num - 1 not in nums_set:
            curr = num
            length = 1

            #只要下一个连续数字存在，就继续向后找
            while curr + 1 in nums_set:
                curr += 1
                length += 1

            #更新最长长度
            res = max(res,length)

    return res


if __name__ == '__main__':
    nums = [100,4,200,1,3,2]
    print(longestConsecutive(nums))