class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def swapPairs(self,head:ListNode) -> ListNode:
        dummy = ListNode(0)
        dummy.next = head
        cur = dummy

        #cur后面至少要有两个节点才需要交换
        while cur.next and cur.next.next:
            node1 = cur.next
            node2 = cur.next.next

            #交换node1和node2
            cur.next = node2
            node1.next = node2.next
            node2.next = node1

            #cur移动到下一组待交换节点的前一个
            cur = node1
        return dummy.next

#数组转链表
def build_list(arr:list) -> ListNode:
    dummy = ListNode()
    p = dummy
    for x in arr:
        p.next = ListNode(x)
        p = p.next
    return dummy.next

#链表转数组
def list_to_arr(node:ListNode) -> list:
    res = []
    while node:
        res.append(node.val)
        node = node.next
    return res

s = Solution()
h1 = build_list([1,2,3,4,5])
print(list_to_arr(s.swapPairs(h1)))