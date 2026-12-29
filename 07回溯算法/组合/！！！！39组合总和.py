class Solution:
    def combinationSum(self,candidates,target):
        res = []
        path = []
        def backtrack(start_index,current_sum):
            #终止条件：和等于target,收集答案
            if current_sum == target:
                res.append(path.copy())
                return

            #和超过target,直接返回（剪枝）
            if current_sum > target:
                return

            for i in range(start_index,len(candidates)):
                num = candidates[i]
                path.append(num)
                current_sum += num
                #可以重复选择当前数字，所以下一层start还是i,不是i+1
                backtrack(i,current_sum)
                #回溯
                current_sum -= num
                path.pop()

        backtrack(0,0)
        return res

if __name__ == "__main__":
    sol = Solution()
    print(sol.combinationSum([1,2,3,4,5,6,7,8,9],9))