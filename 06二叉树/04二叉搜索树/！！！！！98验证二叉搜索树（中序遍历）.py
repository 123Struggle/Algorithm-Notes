class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isValidBST(self, root):
        self.prev = None
        return self.inorder(root)

    def inorder(self, node):
        if node is None:
            return True

        if not self.inorder(node.left):
            return False

        if self.prev is not None and node.val <= self.prev:
            return False

        self.prev = node.val

        return self.inorder(node.right)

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




# class Soultion:
#     def isValidBST(self, root: TreeNode) -> bool:
#         prev = None
#
#         def inorder(node):
#             nonlocal prev
#
#             #递归终止条件
#             if node is None:
#                 return True
#
#             #1.遍历左子树
#             if not inorder(node.left):
#                 return False
#
#             #2.判断当前节点
#             if prev is not None and node.val <= prev:
#                 return False
#
#             prev = node.val
#
#             return inorder(node.right)
#
#         return inorder(root)

###完全套二叉树的中序遍历的写法
# class Solution:
#     def isValidBST(self, root):
#         res = []
#
#         def dfs(node):
#             if not node:
#                 return
#
#             dfs(node.left)
#             res.append(node.val)
#             dfs(node.right)
#
#         dfs(root)
#
#         # 判断中序遍历结果是否严格递增
#         for i in range(1, len(res)):
#             if res[i] <= res[i - 1]:
#                 return False
#
#         return True

