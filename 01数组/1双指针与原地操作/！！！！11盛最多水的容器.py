'''
双向移动双指针
'''

#相向双指针
def maxArea(helight):
    left = 0
    right = len(helight) - 1
    res = 0
    while left < right:
        area = min(helight[left],helight[right]) * (right - left)
        res = max(res, area)
        if helight[left] < helight[right]:
            left += 1
        else:
            right -= 1
    return res


if __name__ == "__main__":
    helight1 = [1,8,6,2,5,4,8,3,7]
    print(maxArea(helight1))

    helight2 = list(map(int,input().split()))
    print(maxArea(helight2))