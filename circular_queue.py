class MyCircularQueue:
    def __init__(self, k):
        self.queue = [0] * k
        self.k = k
        self.front = 0
        self.count = 0

    def enQueue(self, value):
        if self.isFull():
            return False

        rear = (self.front + self.count) % self.k
        self.queue[rear] = value
        self.count += 1
        return True

    def deQueue(self):
        if self.isEmpty():
            return False

        self.front = (self.front + 1) % self.k
        self.count -= 1
        return True

    def Front(self):
        return -1 if self.isEmpty() else self.queue[self.front]

    def Rear(self):
        if self.isEmpty():
            return -1
        rear = (self.front + self.count - 1) % self.k
        return self.queue[rear]

    def isEmpty(self):
        return self.count == 0

    def isFull(self):
        return self.count == self.k