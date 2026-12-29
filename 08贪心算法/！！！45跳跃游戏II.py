class  Solution:
    def jump(self,nums:list[int]) -> int:
        jumps = 0  #跳跃次数
        end = 0   #当前跳跃能够覆盖的边界
        farthest = 0 #下一跳最远能够到达的位置

        for i  in range(len(nums) - 1):
            farthest = max(farthest,i + nums[i])
            if i == end:
                jumps += 1
                end = farthest

        return jumps