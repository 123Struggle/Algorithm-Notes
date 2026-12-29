class ListNode:
    def __init__(self,val = 0,next = None):
        self.val = val
        self.next = next

def reverseList(head:ListNode) -> ListNode:
    #递归终止条件(空节点或者最后一个节点)
    if head is None or head.next is None:
        return head

    #递归反转后面的链表
    new_head = reverseList(head.next)

    head.next.next = head
    head.next = None

    return new_head


def print_list(head: ListNode) -> None:
    res = []
    p = head
    while p:
        res.append(str(p.val))
        p = p.next
    print("->".join(res))


if __name__ == "__main__":
    h = ListNode(1,ListNode(2,ListNode(3,ListNode(4,ListNode(5)))))
    print_list(h)
    h2 = reverseList(h)
    print_list(h2)
