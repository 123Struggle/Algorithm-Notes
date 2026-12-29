
# ==============================
# 1. 定义双向链表节点
# ==============================
class Node:
    def __init__(self, key=0, value=0):

        self.key = key        # 数据的唯一标识
        self.value = value    # 真正存储的数据

        self.prev = None      # 指向前一个节点
        self.next = None      # 指向后一个节点


# ==============================
# 2. 定义 LRU 缓存
# ==============================
class LRUCache:

    def __init__(self, capacity):

        # 缓存最多能够存储多少个节点
        self.capacity = capacity

        # 哈希表：key -> Node节点对象
        # 注意：字典的 value 存储的是节点对象
        # 而不是节点中的 value 数值
        self.cache = {}

        # 创建虚拟头节点和虚拟尾节点
        self.head = Node()
        self.tail = Node()

        # 将两个虚拟节点连接起来
        self.head.next = self.tail
        self.tail.prev = self.head


    # ==============================
    # 3. 从双向链表中删除指定节点
    # ==============================
    def remove(self, node):

        # 获取 node 的前一个节点
        prev = node.prev

        # 获取 node 的后一个节点
        next_node = node.next

        # 让前一个节点直接指向后一个节点
        prev.next = next_node

        # 让后一个节点直接指向前一个节点
        next_node.prev = prev

        # 此时 node 已经脱离双向链表
        # 注意：这里没有删除哈希表中的记录


    # ==============================
    # 4. 将节点插入链表尾部
    # ==============================
    def add_to_tail(self, node):

        # 找到虚拟尾节点前面的节点
        last = self.tail.prev

        # 将 last 和 node 连接起来
        last.next = node
        node.prev = last

        # 将 node 和虚拟尾节点连接起来
        node.next = self.tail
        self.tail.prev = node

        # 此时 node 成为最近使用的节点


    # ==============================
    # 5. 将已有节点移动到尾部
    # ==============================
    def move_to_tail(self, node):

        # 先从原来的位置删除
        self.remove(node)

        # 再插入到尾部
        self.add_to_tail(node)


    # ==============================
    # 6. 查询缓存
    # ==============================
    def get(self, key):

        # 情况一：key 不存在
        if key not in self.cache:
            return -1

        # 情况二：key 存在
        # 通过哈希表快速获取节点对象
        node = self.cache[key]

        # 因为刚刚访问过这个节点
        # 所以它变成了最近使用的节点
        self.move_to_tail(node)

        # 返回节点中真正存储的数据
        return node.value


    # ==============================
    # 7. 插入或更新缓存
    # ==============================
    def put(self, key, value):

        # 情况一：key 已经存在
        if key in self.cache:

            # 找到原来的节点
            node = self.cache[key]

            # 更新节点中存储的数据
            node.value = value

            # 更新也算一次使用
            self.move_to_tail(node)

        # 情况二：key 不存在
        else:

            # 创建一个新的双向链表节点
            node = Node(key, value)

            # 将 key 和节点对象存入哈希表
            self.cache[key] = node

            # 新节点是最近使用的
            # 所以直接插入链表尾部
            self.add_to_tail(node)

            # 判断是否超过缓存容量
            if len(self.cache) > self.capacity:

                # 虚拟头节点后面是真正最旧的节点
                oldest = self.head.next

                # 第一步：从双向链表删除
                self.remove(oldest)

                # 第二步：从哈希表删除
                del self.cache[oldest.key]


    # ==============================
    # 8. 打印缓存（辅助理解）
    # ==============================
    def show(self):

        cur = self.head.next
        result = []

        # 从头向尾遍历真实节点
        while cur != self.tail:

            result.append(f"{cur.key}:{cur.value}")

            cur = cur.next

        print("head <-> " +
              " <-> ".join(result) +
              " <-> tail")


# ==============================
# 9. 测试程序
# ==============================
if __name__ == "__main__":

    # 创建容量为 2 的缓存
    cache = LRUCache(2)

    cache.put(1, 100)
    cache.put(2, 200)
    cache.show()

    print("获取 key=1:", cache.get(1))
    cache.show()

    cache.put(3, 300)
    cache.show()

    print("获取 key=2:", cache.get(2))

    cache.put(1, 999)
    cache.show()

    print("获取 key=1:", cache.get(1))
