class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        res = float('-inf')
        def dfs(node):
            nonlocal res
            if node is None:
                return 0

            #1.计算左子树深长度
            left_depth = max(0,dfs(node.left))

            #2.计算右子树长度
            right_depth = max(0,dfs(node.right))

            #3.更新最大长度
            res = max(res,left_depth+right_depth+node.val)


            #4.返回当前节点的最大深度
            return max(left_depth,right_depth) + node.val
        dfs(root)
        return res

if __name__ == "__main__":
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20)
    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)
    sol = Solution()
    print(sol.maxPathSum(root))