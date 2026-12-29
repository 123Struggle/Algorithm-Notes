# def intersection(nums1:list[int],nums2:list[int])->list[int]:
#     dic = {}
#     res = []
#     for n in nums1:
#         dic[n] = 1
#     for n in nums2:
#         if dic.get(n,0) == 1:
#             res.append(n)
#             dic[n] = 0
#     return res
# from collections import defaultdict

from collections import *

def intersection(self,nums1:list[int],nums2:list[int])->list[int]:
    dic = defaultdict(int)
    res = []
    for n in nums1:
        dic[n] = 1
    for n in nums2:
        if dic[n] == 1:
            res.append(n)
            dic[n] = 0
    return res
if __name__ == '__main__':
    nums1 = [1,2,3,1]
    nums2 = [2,3,4,5]
    res = intersection(nums1,nums2)
    print(res)
