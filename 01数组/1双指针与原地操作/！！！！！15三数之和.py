#1.排序
#2.固定一个，双向指针
#3.去重（三个都要进行去重）


def threeSum(nums: list[int]) -> list[list[int]]:
    n = len(nums)
    res = list()
    nums.sort()
    for i in range(n - 2):
        if nums[i] > 0:
            break
        if i != 0 and nums[i] == nums[i - 1]:
            continue
        left = i + 1
        right = n - 1
        while left < right:
            if nums[i] + nums[left] + nums[right] > 0:
                right -= 1
            elif nums[i] + nums[left] + nums[right] < 0:
                left += 1
            else:
                res.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1
    return res

if __name__ == '__main__':
    print(threeSum([-1, 0, 1, 2, -1, -4]))
