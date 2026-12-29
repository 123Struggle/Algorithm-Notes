class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class MyLinkedList:
    def __init__(self):
        self.dummy = ListNode(0)
        self.size = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1
        cur = self.dummy.next
        for _ in range(index):
            cur = cur.next
        return cur.val

    def addAtHead(self, val: int) -> None:
        self.addAtIndex(0, val)

    def addAtTail(self, val: int) -> None:
        self.addAtIndex(self.size, val)

    def addAtIndex(self, index: int, val: int) -> None:
        if index > self.size:
            return
        if index < 0:
            index = 0
        cur = self.dummy
        for _ in range(index):
            cur = cur.next
        new_node = ListNode(val)
        new_node.next = cur.next
        cur.next = new_node
        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return
        cur = self.dummy
        for _ in range(index):
            cur = cur.next
        cur.next = cur.next.next
        self.size -= 1

# ========== 测试工具函数 ==========
def printLinkedList(linkedList: MyLinkedList):
    """把链表转成列表打印，方便看结果"""
    res = []
    cur = linkedList.dummy.next
    while cur:
        res.append(cur.val)
        cur = cur.next
    print("当前链表：", res)

# ========== LeetCode示例测试用例 ==========
if __name__ == "__main__":
    obj = MyLinkedList()
    print("新建链表")
    printLinkedList(obj)

    obj.addAtHead(1)
    print("addAtHead(1)")
    printLinkedList(obj)

    obj.addAtTail(3)
    print("addAtTail(3)")
    printLinkedList(obj)

    obj.addAtIndex(1,2)
    print("addAtIndex(1,2)")
    printLinkedList(obj)

    print("get(1) =", obj.get(1))

    obj.deleteAtIndex(1)
    print("deleteAtIndex(1)")
    printLinkedList(obj)

    print("get(1) =", obj.get(1))
