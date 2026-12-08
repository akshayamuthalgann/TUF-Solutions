class ArrayQueue:
    def __init__(self):

        self.queue = []
        self.front = 0

    def push(self, x):

        self.queue.append(x)
 

    def pop(self):

        if self.isEmpty() :
            return -1
        
        ele = self.queue[self.front]
        self.front +=1

        if self.front == len(self.queue):

            self.front = 0
            self.queue = []

        return ele


    def peek(self):
        if self.isEmpty():
            return -1

        return self.queue[self.front]
     

    def isEmpty(self):

        return self.front == len(self.queue)
