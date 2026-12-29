from collections import deque


# 1. 定义二叉树节点
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def invertTree(self,root):
        #2.递归终止条件
        if root is None:
            return None

        #3.交换当前节点的左右孩子
        root.left,root.right = root.right,root.left

        #4.递归翻转左子树，右子树
        self.invertTree(root.left)
        self.invertTree(root.right)

        #返回翻转后的根节点
        return root
