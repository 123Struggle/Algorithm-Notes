class TreeNode:
    def __init__(self,val = 0,left = None,right = None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def lowestCommonAncestor(self,root,p,q):
        #递归到空，或root本身就是p  q，直接返回
        if not root or root is p or root is q:
            return root
        left = self.lowestCommonAncestor(root.left,p,q)
        right = self.lowestCommonAncestor(root.right,p,q)

        #p,q一个在左，一个在右 ————————当前root就是最近公共祖先
        if left and right:
            return root

        #否则p  q都在同一边,返回非空的那一侧结果
        return left or right


if __name__=="__main__":
    n3 = TreeNode(3); n5 = TreeNode(5); n1 = TreeNode(1)
    n6 = TreeNode(6); n2 = TreeNode(2); n0 = TreeNode(0); n8 = TreeNode(8)
    n7 = TreeNode(7); n4 = TreeNode(4)
    n3.left, n3.right = n5, n1
    n5.left, n5.right = n6, n2
    n1.left, n1.right = n0, n8
    n2.left, n2.right = n7, n4

    s = Solution()
    cases = [
        (n5, n1),   # 期待 3
        (n6, n2),   # 期待 5
        (n7, n4),   # 期待 2
        (n5, n4),   # 期待 5（p 本身就是祖先）
        (n3, n8),   # 期待 3（root 就是祖先）
    ]
    for p, q in cases:
        anc = s.lowestCommonAncestor(n3, p, q)
        print(f"LCA({p.val}, {q.val}) = {anc.val}")