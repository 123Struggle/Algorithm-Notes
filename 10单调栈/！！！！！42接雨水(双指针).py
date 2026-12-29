class Solution:
    def trap(self,height:list)->int:
        left = 0
        right = len(height)-1

        leftMax = 0
        rightMax = 0

        res = 0

        while left < right:
            #更新左右两侧的最高柱子
            leftMax = max(height[left],leftMax)
            rightMax = max(height[right],rightMax)

            if leftMax < rightMax:
                res += leftMax - height[left]
                left += 1

            #右侧最高柱子更矮或相等，处理右边
            else:
                res += rightMax - height[right]
                right -= 1

        return res
if __name__ == "__main__":
    height = [4, 2, 0, 3, 2, 5]

    print(Solution().trap(height))