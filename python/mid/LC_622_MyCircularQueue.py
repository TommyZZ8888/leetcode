# 设计你的循环队列实现。 循环队列是一种线性数据结构，其操作表现基于 FIFO（先进先出）原则并且队尾被连接在队首之后以形成一个循环。它也被称为“环形缓冲器”。
#
# 循环队列的一个好处是我们可以利用这个队列之前用过的空间。在一个普通队列里，一旦一个队列满了，我们就不能插入下一个元素，即使在队列前面仍有空间。但是使用循环队列，我们能使用这些空间去存储新的值。
#
# 你的实现应该支持如下操作：
#
# MyCircularQueue(k): 构造器，设置队列长度为 k 。
# Front: 从队首获取元素。如果队列为空，返回 -1 。
# Rear: 获取队尾元素。如果队列为空，返回 -1 。
# enQueue(value): 向循环队列插入一个元素。如果成功插入则返回真。
# deQueue(): 从循环队列中删除一个元素。如果成功删除则返回真。
# isEmpty(): 检查循环队列是否为空。
# isFull(): 检查循环队列是否已满。

class MyCircularQueue:

    def __init__(self, k: int):
        self.quque = [0] * k
        self.head = -1
        self.tail = 0
        self.k = k
        self.size = 0

    def enQueue(self, value: int) -> bool:
        if (self.isFull()):
            return False
        self.head = (self.head + 1) % self.k
        self.quque[self.head] = value
        self.size += 1
        return True

    def deQueue(self) -> bool:
        if (self.isEmpty()):
            return False
        self.tail = (self.tail + 1) % self.k
        self.size -= 1
        return True

    def Front(self) -> int:
        if (self.isEmpty()):
            return -1
        return self.quque[self.head]

    def Rear(self) -> int:
        if (self.isEmpty()):
            return -1
        return self.quque[self.tail]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size >= self.k


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()


if __name__ == '__main__':
    my_circular_queue = MyCircularQueue(3)
    print(my_circular_queue.enQueue(1))
    print(my_circular_queue.enQueue(2))
    print(my_circular_queue.enQueue(4))
    print(my_circular_queue.enQueue(5))
    print(my_circular_queue.Rear())
    print(my_circular_queue.isFull())

    print(my_circular_queue.deQueue())
    print(my_circular_queue.deQueue())

    print(my_circular_queue.Front())
