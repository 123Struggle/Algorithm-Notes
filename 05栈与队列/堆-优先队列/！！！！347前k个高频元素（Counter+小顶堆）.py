# 优先队列本质上就是堆
# Counter 本质就是哈希表,主要用来进行计数
#sorted(nums, reverse=True)  从大到小排序

import heapq
from collections import Counter


class Solution:
    def topKFrequent(self, nums, k):

        # 第一步：哈希表统计每个数字出现的频率
        count = Counter(nums)
        # 初始化小顶堆，堆里面存放元组（频率，数字）
        heap = []
        # 遍历哈希表中的每一对【数字：频率】
        for num, freq in count.items():  #count.items()表示提取键值
            # 将（频率，数字）压入小顶堆，heapq自动维护堆结构
            heapq.heappush(heap, (freq, num))
            # 如果堆的元素数量超过k，就把堆顶（当前堆里频率最小的元素）弹出
            if len(heap) > k:
                heapq.heappop(heap)

        res = sorted(heap, key=lambda x: x[0])
        return [num for freq, num in res]
        # 收集结果，只取元组里的数字部分，不需要频率
        # res = [x[1] for x in heap]
        # res = []
        # for x in heap:
        #     res.append(x[1])
        #
        # return res


if __name__ == '__main__':
    nums = [1, 1, 2, 4, 4, 4, 7]
    k = 2
    print(Solution().topKFrequent(nums, k))