class Queue:
    def __init__(self,size):
        self.front = 0
        self.rear = 0
        self.size = size
        self.available = size
        self.queue = [None]*size

    def joinline(self,element):
        if self.available == 0:
            print("Queue Overflow")
        else:
            self.queue[self.rear] = element
            self.rear = (self.rear+1) % self.size
            self.available = self.available-1
    
    def serve(self):
        print(str(self.queue[self.front])+" Has left the line")
        if self.available == self.size:
            print("Queue Underflow")
        else:
            self.queue[self.front] = None
            self.front = (self.front+1) % self.size
            self.available = self.available+1
        


    def first(self):
        print(self.queue[self.front])

    def last(self):
        print(self.queue[self.rear-1])

    def display(self):
        print(self.queue)



queue = Queue(10)
queue.joinline("Alice")
queue.joinline("Bob")
queue.joinline("Charlie")
queue.joinline("David")
queue.joinline("Evan")



queue.serve()
queue.serve()
queue.serve()
queue.serve()
queue.serve()