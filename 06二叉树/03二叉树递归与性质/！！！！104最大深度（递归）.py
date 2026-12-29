class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxDepth(self,root):
        #1.递归终止条件，空节点深度为0
        if root is None:
            return 0

        #2.分别计算左子树和右子树的最大深度
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        #3.当前树的最大深度 = 较大子树深度 + 当前节点这一层
        return max(left_depth,right_depth)+1

# 构建测试二叉树
if __name__ == "__main__":
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20)
    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)

    # 调用函数并打印结果
    solution = Solution()
    result = solution.maxDepth(root)
    print("二叉树的最大深度：", result)
