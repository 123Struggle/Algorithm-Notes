class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
def diameterOfBinaryTree(root:TreeNode) -> int:
    res = 0
    def dfs(node):
        nonlocal res
        if node is None:
            return 0

        #1.计算左子树深度
        left_depth = dfs(node.left)

        #2.计算右子树深度
        right_depth = dfs(node.right)

        #3.更新最大直径
        res = max(res,left_depth+right_depth)


        #4.返回当前节点的最大深度
        return max(left_depth,right_depth) + 1
    dfs(root)
    return res

if __name__ == "__main__":
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20)
    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)
    print(diameterOfBinaryTree(root))