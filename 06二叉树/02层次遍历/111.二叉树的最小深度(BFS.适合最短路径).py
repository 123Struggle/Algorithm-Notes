from collections import deque
class TreeNode:
    def __init__(self,x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def minDepth(self,root):
        if not root:
            return 0
        q = deque([root])

        depth = 0
        while q:
            depth += 1
            n = len(q)
            for _ in range(n):
                node = q.popleft()
                #判断：叶子节点！左右都为空
                if not node.left and not node.right:
                    return depth
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return depth