class ArrayStack:
    def __init__(self):

        self.stack = []
        self.topi = -1

    def push(self, x):

        self.stack.append(x)
        self.topi+=1
 
    def pop(self):

        if self.isEmpty():
            return -1

        ele = self.stack[self.topi]
        self.stack.pop()
        self.topi-=1
        return ele


    def top(self):

        if self.isEmpty():
            return -1
        
        return self.stack[self.topi]
     

    def isEmpty(self):

        return self.topi == -1
