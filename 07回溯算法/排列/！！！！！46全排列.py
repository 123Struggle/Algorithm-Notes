


# 46 全排列 回溯代码
class Solution:
    def permute(self, nums):
        res = []
        path = []
        used = [False] * len(nums)
        def backtrack():
            if len(path) == len(nums):
                res.append(path.copy())
                return
            for i in range(len(nums)):
                if not used[i]:
                    used[i] = True
                    path.append(nums[i])
                    backtrack()
                    path.pop()
                    used[i] = False
        backtrack()
        return res

if __name__ == '__main__':
    nums = [1,2,3]
    print(Solution().permute(nums))

