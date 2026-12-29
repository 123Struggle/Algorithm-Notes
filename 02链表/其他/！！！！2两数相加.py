
# 1. 定义链表节点
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# 2. 核心算法
class Solution:
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode(0)
        cur = dummy
        carry = 0

        while l1 or l2 or carry:
            x = l1.val if l1 else 0
            y = l2.val if l2 else 0

            total = x + y + carry

            digit = total % 10
            carry = total // 10

            cur.next = ListNode(digit)
            cur = cur.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return dummy.next


# 3. 构造链表
def build_linked_list(nums):
    dummy = ListNode(0)
    cur = dummy

    for num in nums:
        cur.next = ListNode(num)
        cur = cur.next

    return dummy.next


# 4. 将结果链表转换为列表
def linked_list_to_list(head):
    result = []

    while head:
        result.append(head.val)
        head = head.next

    return result


# 5. 测试
if __name__ == "__main__":
    solution = Solution()

    l1 = build_linked_list([2, 4, 3])
    l2 = build_linked_list([5, 6, 4])

    result = solution.addTwoNumbers(l1, l2)
    print(linked_list_to_list(result))

    # 输出：[7, 0, 8]

    l1 = build_linked_list([9, 9])
    l2 = build_linked_list([1])

    result = solution.addTwoNumbers(l1, l2)
    print(linked_list_to_list(result))

    # 输出：[0, 0, 1]
