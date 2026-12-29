from collections import deque

'''
一共需要定义三个变量
1.q:遍历所有的节点
2.cur_level:存放当前层的节点的值
3.res:把每一层的节点的值存放在res里面，res是二维数组
'''

# - 队列 BFS：deque + popleft
# - 栈 DFS：list + pop ()

#二叉树定义
class TreeNode:
    def __init__(self,val = 0,left = None,right = None):
        self.val  = val
        self.left =left
        self.right = right

class Solution:
    def levelOrder(self,root) -> list[list[int]]:
        res = []
        if not root:
            return res

        q = deque([root]) #deque需要把列表传入   作为队列装所有的节点

        while q:
            level_size = len(q)  # 当前层的节点数量
            cur_level = []  #存放当前层的数值
            for _ in range(level_size):
                node = q.popleft()
                cur_level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            res.append(cur_level)  #最终结果
        return res

if __name__ == '__main__':
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20)
    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)

    sol = Solution()
    print(sol.levelOrder(root))



