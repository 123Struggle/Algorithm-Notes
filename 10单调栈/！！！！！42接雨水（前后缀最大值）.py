class Solution:
    def trap(self,helight:list[int]) -> int:
        n = len(helight)
        if n == 0:
            return 0

        leftMax = [0] * n
        rightMax = [0] * n
        res = 0

        #1.从左向右，记录左侧最高柱子
        leftMax[0] = helight[0]

        for i in range(1,n):
            leftMax[i] = max(leftMax[i-1],helight[i])

        #2.从右向左，记录右侧最高柱子
        rightMax[n - 1] = helight[n - 1]

        for i in range(n-2,-1,-1):
            rightMax[i] = max(rightMax[i+1],helight[i])

        #3.计算每个位置能够接住的雨水
        for i in range(n):
            res += min(leftMax[i],rightMax[i]) - helight[i]

        return res

if __name__ == '__main__':
    helight = [4,2,0,3,2,5]

    print(Solution().trap(helight))