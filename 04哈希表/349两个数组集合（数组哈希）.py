def intersection(nums1:list[int], nums2:list[int]) -> list[int]:
    record = [0] * 1001
    for n in nums1:
        record[n] = 1
    res = []
    for n in nums2:
        if record[n] == 1:
            res.append(n)
            record[n] = 0
    return res
if __name__ == '__main__':
    nums1 = [1,2,3,1]
    nums2 = [2,3,4,5]
    res = intersection(nums1,nums2)
    print(res)