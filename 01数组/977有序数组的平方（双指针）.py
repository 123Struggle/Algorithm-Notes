def sortedSquares( nums: list[int]) -> list[int]:
    n = len(nums)
    res = [0] * n  #定义一个长度为n，每个元素为0的数组
    left = 0
    right = n - 1
    #从后往前放
    pos = n - 1
    while left <= right:
        left_sq = nums[left] ** 2
        right_sq = nums[right] ** 2
        if left_sq > right_sq:
            res[pos] = left_sq
            left += 1
        else:
            res[pos] = right_sq
            right -= 1
        pos -= 1
    return res

# 测试
if __name__ == "__main__":
    nums_str = input()
    nums = list(map(int, nums_str.split()))
    print(sortedSquares(nums))
