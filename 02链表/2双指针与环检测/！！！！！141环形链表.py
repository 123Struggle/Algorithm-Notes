class ListNode:
    def __init__(self,val = 0,next = None):
        self.val = val
        self.next = next


class Solution:
    def hasCycle(self,head):
        slow = fast = head
        while fast and fast.enxt:
            fast = fast.next.next
            slow = slow.next
            if slow == fast:
                return True
                break
        return False

