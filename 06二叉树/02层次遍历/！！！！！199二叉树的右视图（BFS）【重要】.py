from collections import deque

class TreeNode:
    def __init__(self,val = 0,left = None,right = None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def rightSideView(self,root):
        if not root:
            return []
        res = []
        q = deque([root])

        while q:
            n = len(q)
            for i in range(n):
                node = q.popleft()
                #重点：i == n - 1代表这一层最后一个
                if i == n - 1:
                    res.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return res

if __name__ == "__main__":
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)
    root.right.left = TreeNode(6)
    sol = Solution()
    print(sol.rightSideView(root))