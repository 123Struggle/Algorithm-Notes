class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def swapPairs(self, head: ListNode) -> ListNode:
        # 终止条件：空链表或者只剩一个节点
        if not head or not head.next:
            return head

        next_node = head.next
        # 递归处理后面的链表，head指向递归返回结果
        head.next = self.swapPairs(next_node.next)
        # 交换
        next_node.next = head
        return next_node
