
class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:

        # 哈希表：前缀和 -> 出现次数
        hash_map = {0: 1}

        # 当前前缀和
        pre_sum = 0

        # 满足条件的子数组数量
        res = 0

        for num in  nums:

            # 1. 更新当前前缀和
            pre_sum += num

            # 2. 查找之前是否出现过需要的前缀和
            if pre_sum - k in hash_map:
                res += hash_map[pre_sum - k]

            # 3. 记录当前前缀和出现的次数
            hash_map[pre_sum] = hash_map.get(pre_sum, 0) + 1

        return res


if __name__ == "__main__":
    nums = [1, 2, 3]
    k = 3

    solution = Solution()
    print(solution.subarraySum(nums, k))
