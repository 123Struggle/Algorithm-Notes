

class ListNode:
    def __init__(self, val = 0,next = None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head:ListNode, n:int) -> ListNode:
        dummy = ListNode(0,head)
        slow = dummy
        fast = dummy

        #fast先往前走n步
        for _ in range(n):
            fast = fast.next

        #然后fast走到结尾，此时要删除的就是就是slow的下一个节点了
        while fast.next:
            slow = slow.next
            fast = fast.next

        #删除slow的下一个节点
        slow.next = slow.next.next
        return dummy.next


#把列表转成链表
def build_list(arr:list) -> ListNode:
    dummy = ListNode()
    p = dummy
    for x in arr:
        p.next = ListNode(x)
        p = p.next
    return dummy.next

#链表转列表打印
def print_list(node):
    res = []
    while node:
        res.append(node.val)
        node = node.next
    print(res)



if __name__ == "__main__":
    sol = Solution()
    # 示例1： [1,2,3,4,5], n=2 → [1,2,3,5]
    head1 = build_list([1,2,3,4,5])
    new_head1 = sol.removeNthFromEnd(head1, 2)
    print_list(new_head1)

    #构造链表
    n1 = ListNode(1)
    n2 = ListNode(2)
    n3 = ListNode(3)
    n4 = ListNode(4)
    n5 = ListNode(5)
    n1.next = n2
    n2.next = n3
    n3.next = n4
    n4.next = n5
    new_head2 = sol.removeNthFromEnd(n1,2)
    print(new_head2)

