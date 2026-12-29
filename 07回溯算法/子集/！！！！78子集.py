class Solution:
    def subsets(self,nums):
        res = []
        path = []
        res = []
        
        def backtrack(start_index):
            #每次进入递归，先把当前path加入结果
            res.append(path.copy())

            for i in range(start_index,len(nums)):
                path.append(nums[i])
                backtrack(i+1)
                path.pop()

        backtrack(0)
        return res

if __name__ == '__main__':
    nums = [1,2,3]
    print(Solution().subsets(nums))

