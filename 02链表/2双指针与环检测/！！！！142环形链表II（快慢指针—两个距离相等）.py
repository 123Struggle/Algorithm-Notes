class ListNode:
    def __init__(self,val=0,next=None):
        self.val = val
        self.next = next
class Solution:
    def detectCycle(self,head:ListNode) -> ListNode:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                p = head
                while p != slow:
                    p = p.next
                    slow = slow.next
                return p
        return None
if __name__ == "__main__":
    n0 = ListNode(3)
    n1 = ListNode(2)
    n2 = ListNode(0)
    n3 = ListNode(-4)
    n0.next = n1
    n1.next = n2
    n2.next = n3
    n3.next = n1

    sol = Solution()
    res = sol.detectCycle(n0)
    print(res.val)