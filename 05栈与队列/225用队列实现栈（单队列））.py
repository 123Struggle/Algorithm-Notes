"""
辅助队列可以去掉，每次新元素进栈的时候，把已经进入的给出来，然后重新入队
"""
from collections import deque

class Mystack:
    def __init__(self):
        self.q = deque()

    def push(self, x: int) -> None:
        size = len(self.q)
        self.q.append(x)
        #将前面size个元素挪到队尾
        for _ in range(size):
            self.q.append(self.q.popleft())

    def pop(self) -> int:
        return self.q.popleft()

    def top(self) -> int:
        return self.q[0]

    def empty(self) -> bool:
        return len(self.q) == 0