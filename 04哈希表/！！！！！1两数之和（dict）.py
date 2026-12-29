def twoSum(nums, target):
    records = {}
    for index, value in enumerate(nums):
        complement = target - value
        if complement in records:
            return [records[complement], index]
        records[value] = index
    return []



if __name__ == "__main__":
    # 读取nums：输入样例：2 7 11 15
    nums = list(map(int, input().split()))
    # 读取target：输入样例：9
    target = int(input())

    res = twoSum(nums, target)
    # 打印结果，多个数字空格隔开，ACM常用格式
    print(res[0], res[1])
