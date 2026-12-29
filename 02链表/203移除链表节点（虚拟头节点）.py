#定义节点：
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def removeElements(self,head:ListNode,val:int) -> ListNode:
        dummy = ListNode()
        dummy.next = head
        cur = dummy
        while cur.next:
            if cur.next.val == val:
                cur.next = cur.next.next
            else:
                cur = cur.next
        return dummy.next


#数组转链表：
def build_list(arr:list):
    dummy = ListNode()
    p = dummy
    for i in arr:
        p.next = ListNode(i)
        p = p.next
    return dummy.next

def list_to_arr(node:ListNode):
    res = []
    while node:
        res.append(node.val)
        node = node.next
    return res

sol = Solution()
h1 = build_list([1,2,3,4,5])
print(list_to_arr(sol.removeElements(h1,1)))