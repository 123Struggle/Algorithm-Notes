from  collections import deque

class TreeNode:
    def __init__(self,left=None,right=None):
        self.val = left
        self.left = left
        self.right = right

class Solution:
    def maxDepth(self,root):
        if not root:
            return 0

        q = deque([root])
        depth = 0
        while q:
            n = len(q)
            for _ in range(n):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            depth += 1
        return depth