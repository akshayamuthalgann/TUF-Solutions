from collections import deque
class QueueStack:
    
    def __init__(self):

        self.stack = deque()

    def push(self, x):

        self.stack.append(x)

        for i in range(len(self.stack)-1):

            self.stack.append(self.stack.popleft())

    def pop(self):

        if self.isEmpty():
            return -1
        
        return self.stack.popleft()


    def top(self):

        if self.isEmpty():
            return -1

        return self.stack[0]
     

    def isEmpty(self):

        return len(self.stack) == 0
