#定义链表节点
class ListNode:
    def __init__(self,val = 0,next = None):
        self.val = val
        self.next = next

#反转链表函数
def reverseList(head:ListNode) -> ListNode:
    prev = None
    cur = head
    while cur:
        next_node = cur.next
        cur.next = prev
        prev = cur
        cur = next_node
    return prev

def print_list(head):
    res = []
    p = head
    while p:
        res.append(str(p.val))
        p = p.next
    print('->'.join(res))

if __name__ == '__main__':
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
    print("原链表： ")
    print_list(n1)
    new_head = reverseList(n1)
    print_list(new_head)