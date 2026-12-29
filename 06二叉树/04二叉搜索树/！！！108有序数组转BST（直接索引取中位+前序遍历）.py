'''
- 数组已升序，BST 中序遍历也是升序，所以数组的「中间元素」就是根节点。
- 递归把中间元素作为根，左半部分建左子树，右半部分建右子树，即可得到一棵高度平衡的 BST。
- `mid = (left + right) // 2` 靠左取中，符合题目要求「如果有多种结果，返回任意一种」。
'''

class TreeNode:
    def __init__(self,val = 0,left = None,right = None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def sortedArrayToBST(self,nums:list[int]):
        def build(left,right):
            if left > right:return None

            #取中间元素作为根节点
            mid = (left + right) // 2
            root = TreeNode(nums[mid])
            root.left = build(left,mid - 1)
            root.right = build(mid + 1,right)
            return root
        return build(0,len(nums) - 1)

#进行层次输出
def level_order(root):
    if not root:return []
    res = []
    queue = [root]
    while queue:
        node = queue.pop(0)
        if node:
            res.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            res.append(None)

    #去掉末尾多余的空节点
    while res and res[-1] is None:
        res.pop()

    return res

if __name__ == "__main__":
    s = Solution()

    test_cases = [
        [-10, -3, 0, 5, 9],
        [1, 3],
        [1, 2, 3, 4, 5, 6, 7],
        [],
    ]

    for nums in test_cases:
        root = s.sortedArrayToBST(nums)
        print(f"输入: {nums}")
        print(f"输出(层序): {level_order(root)}")
        print("-" * 40)
