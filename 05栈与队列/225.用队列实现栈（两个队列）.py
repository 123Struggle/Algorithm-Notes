"""
一个作为主队列，一个作为辅助队列，用于入栈辅助使用
"""


from collections import deque

class MyStack:

    def __init__(self):
        self.q1 = deque()  # 主队列，保存元素
        self.q2 = deque()  # 辅助队列

    def push(self, x: int) -> None:
        # 新元素先放入空的q2
        self.q2.append(x)
        # 把q1所有元素转移到q2
        while self.q1:
            self.q2.append(self.q1.popleft())
        # 交换q1 q2，q1继续作为主队列
        self.q1, self.q2 = self.q2, self.q1

    def pop(self) -> int:
        # q1队首就是栈顶
        return self.q1.popleft()

    def top(self) -> int:
        return self.q1[0]

    def empty(self) -> bool:
        return len(self.q1) == 0
