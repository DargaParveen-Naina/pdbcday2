class Queue:
    def __init__(self):
        self.inner_list = []
        print("Queue is created")

    def enqueue(self, elem):
        self.inner_list.append(elem)

    def size(self):
        return len(self.inner_list)

    def is_empty(self):
        return len(self.inner_list) == 0

    def peek(self):
        if self.is_empty():
            raise Exception("No elements in the queue")
        return self.inner_list[0]   

    def dequeue(self):
        if self.is_empty():
            raise Exception("No elements in the queue")
        return self.inner_list.pop(0)   


q1 = Queue()

q1.enqueue(10)
q1.enqueue("hello")
q1.enqueue(50)
q1.enqueue("test")
print(q1.peek())

q1.enqueue(999)

print(q1.size())
print(q1.is_empty())

print(q1.dequeue())
print(q1.size())
print(q1.dequeue())
print(q1.dequeue())
print(q1.dequeue())
print(q1.dequeue())