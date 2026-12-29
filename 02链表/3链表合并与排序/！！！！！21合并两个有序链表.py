
# 1. 定义链表节点
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# 2. 核心算法
class Solution:
    def mergeTwoLists(self, l1, l2):
        dummy = ListNode(0)
        cur = dummy

        while l1 and l2:
            if l1.val <= l2.val:
                cur.next = l1
                l1 = l1.next
            else:
                cur.next = l2
                l2 = l2.next

            cur = cur.next

        cur.next = l1 if l1 else l2
        return dummy.next


# 3. 构造链表
def build_linked_list(nums):
    dummy = ListNode(0)
    cur = dummy

    for num in nums:
        cur.next = ListNode(num)
        cur = cur.next

    return dummy.next


# 4. 打印链表
def print_linked_list(head):
    result = []

    while head:
        result.append(str(head.val))
        head = head.next

    print(" -> ".join(result))


# 5. 测试程序
if __name__ == "__main__":
    l1 = build_linked_list([1, 2, 4])
    l2 = build_linked_list([1, 3, 4])

    solution = Solution()
    result = solution.mergeTwoLists(l1, l2)

    print_linked_list(result)
    # 输出：1 -> 1 -> 2 -> 3 -> 4 -> 4
