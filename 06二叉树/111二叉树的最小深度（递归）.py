class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def minDepth(self,root):
        if root is None:
            return 0

        if root.left is None:
            return self.minDepth(root.right)+1

        if root.right is None:
            return self.minDepth(root.left)+1

        #左右子树都存在，选择较小的深度
        left_depth = self.minDepth(root.left)
        right_depth = self.minDepth(root.right)

        return min(left_depth,right_depth)+1

# 测试代码
if __name__ == "__main__":
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20)
    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)

    solution = Solution()
    result = solution.minDepth(root)

    print("二叉树的最小深度：", result)
