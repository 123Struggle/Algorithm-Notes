
# 1. 定义链表节点
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# 2. 核心算法
class Solution:
    def reverseKGroup(self, head, k):
        dummy = ListNode(0, head)
        group_prev = dummy

        while True:
            # 1. 检查剩余节点是否够 k 个
            kth = group_prev

            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next

            # 2. 记录当前组第一个节点
            first = group_prev.next

            # 3. 头插法，操作 k-1 次
            for _ in range(k - 1):
                moving = first.next

                first.next = moving.next
                moving.next = group_prev.next
                group_prev.next = moving

            # 4. 移动到下一组
            group_prev = first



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

    head = build_linked_list([1, 2, 3, 4, 5])
    k = 2

    solution = Solution()
    result = solution.reverseKGroup(head, k)

    print("翻转后的链表：")
    print_linked_list(result)
