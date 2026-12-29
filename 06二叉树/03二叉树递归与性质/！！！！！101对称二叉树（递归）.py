# 1. 定义二叉树节点
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSymmetric(self, root) -> bool:
        if root is None:
            return True

        return self.isMirror(root.left,root.right)

    def isMirror(self,left,right):
        #2.两个节点都为空，说明这一切是对称的
        if left is None and right is None:
            return True

        #3.只有一个节点为空，说明不对称
        if left is None or right is None:
            return False

        if left.val != right.val:
            return False

        #5.比较外侧和内侧的节点是否分别对称
        outside = self.isMirror(left.left,right.right)
        inside = self.isMirror(left.right,right.left)
        return outside and inside

if __name__ == "__main__":
    # 对称二叉树：
    #         1
    #       /   \
    #      2     2
    #     / \   / \
    #    3   4 4   3

    root = TreeNode(1)
    root.left = TreeNode(2, TreeNode(3), TreeNode(4))
    root.right = TreeNode(2, TreeNode(4), TreeNode(3))

    solution = Solution()
    result = solution.isSymmetric(root)

    print("这棵二叉树是否对称：", result)