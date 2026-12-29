def removeElement(nums:list[int],val:int) -> int:
    #慢指针：记录新数组有效元素存放位置
    slow = 0
    #fast快指针，遍历数组

    for fast in range(len(nums)):
        if nums[fast] != val:
            nums[slow] = nums[fast]
            slow += 1
    return slow
if __name__ == "__main__":
    nums_str = input()
    nums = list(map(int,nums_str.split()))
    val = int(input())
    res = removeElement(nums,val)
    print(f"新长度为{res}")
    print(f"新数组前{res}个元素：{nums[:res]}")