'''
set自动去重，查找O（1）
'''


def intersection(nums1:list[int],nums2:list[int])->list[int]:
    s1 = set(nums1)
    res = []
    for num in nums2:
        if num in s1:
            res.append(num)
            s1.remove(num)
    return res

if __name__ == '__main__':
    nums1 = [1,2,3,1]
    nums2 = [2,3,4,5]
    res = intersection(nums1,nums2)
    print(res)