from operator import and_


# 1. 定义二叉树节点
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isValidBST(self, root):
        #2.递归验证当前节点是否满足取值范围
        def validate(node,lower,upper):

            #3空节点不违反二叉搜索树规则
            if node is None:
                return True

            #4.当前节点必须严格处于上下界之间
            if not(lower < node.val < upper):
                return False

            return (validate(node.left,lower,node.val) and validate(node.right,node.val,upper))


        return validate(root,float("-inf"),float("inf"))


# 测试代码
if __name__ == "__main__":
    # 合法的二叉搜索树
    root1 = TreeNode(5)
    root1.left = TreeNode(3, TreeNode(2), TreeNode(4))
    root1.right = TreeNode(7, TreeNode(6), TreeNode(8))

    solution = Solution()
    print("测试1：", solution.isValidBST(root1))

    # 不合法：6 位于根节点 5 的左子树中
    root2 = TreeNode(5)
    root2.left = TreeNode(3, None, TreeNode(6))
    root2.right = TreeNode(7)

    print("测试2：", solution.isValidBST(root2))
