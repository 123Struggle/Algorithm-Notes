class ListNode:
    def __init__(self,val = 0,next = None):
        self.val = val
        self.next = next
class Solution:
    def getIntersectionNode(self,headA:ListNode,headB:ListNode) -> ListNode:
        pA = headA
        pB = headB
        while pA != pB:
        # pA不为空就后移，为空切换为headB
            if pA:
                pA = pA.next
            else:
                pA = headB
            if pB:
                pB = pB.next
            else:
                pB = headA
        return pA

#列表转链表
def build_list(arr:list) -> ListNode:
    dummy = ListNode()
    p = dummy
    for x in arr:
        p.next = ListNode(x)
        p = p.next
    return dummy.next

#链表转列表
def print_list(node:ListNode):
    res = []
    while node:
        res.append(node.val)
        node = node.next
    print(res)

if __name__=='__main__':
    sol = Solution()
    common = build_list([8,4,5])
    headA = build_list([4,1])
    curA = headA
    while curA.next:
        curA = curA.next
    curA.next = common

    headB = build_list([4,1,2])
    curB = headB
    while curB.next:
        curB = curB.next
    curB.next = common

    ans = sol.getIntersectionNode(headA,headB)
    if ans:
        print("相交节点val: ",ans.val)
    else:
        print("无交点")
