from difflib import restore


class TreeNode:
    def __init__(self,val = 0,left = None,right = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def kthSmallest(self,root,k) -> int:
        res = None
        def inorder(node):
            nonlocal res,k
            if node is None:
                return  False
            if inorder(node.left):
                return True

            k  -= 1
            if k == 0:
                res = node.val
                return  True

            if inorder(node.right):
                return True

            return False

        inorder(root)
        return res

if __name__ == "__main__":

    root1 = TreeNode(5)
    root1.left = TreeNode(3, TreeNode(2), TreeNode(4))
    root1.right = TreeNode(7, TreeNode(6), TreeNode(8))

    solution = Solution()
    print("测试1：", solution.kthSmallest(root1,5))

####完全套中序遍历的写法
# class Solution:
#     def kthSmallest(self, root, k):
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
#         # 返回第 k 小的元素
#         return res[k - 1]