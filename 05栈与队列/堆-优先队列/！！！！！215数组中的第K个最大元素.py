import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap = []
        for num in nums:
            heapq.heappush(heap, num)
            if len(heap) > k:
                heapq.heappop(heap)
        return heap[0]


# 测试
if __name__ == "__main__":
    nums = [3, 2, 1, 5, 6, 4]
    k = 2

    solution = Solution()
    print(solution.findKthLargest(nums, k))





# import heapq
#
# class Solution:
#     def findKthLargest(self, nums, k):
#
#         # 1. 取前 k 个元素建立小顶堆
#         heap = nums[:k]
#         heapq.heapify(heap)
#
#         # 2. 遍历剩余元素
#         for num in nums[k:]:
#
#             # 当前元素比堆顶大，替换堆顶
#             if num > heap[0]:
#                 heapq.heapreplace(heap, num)
#
#         # 3. 堆顶就是第 k 大元素
#         return heap[0]
#
#
# if __name__ == "__main__":
#     nums = [3, 2, 1, 5, 6, 4]
#     k = 2
#
#     solution = Solution()
#     print(solution.findKthLargest(nums, k))
