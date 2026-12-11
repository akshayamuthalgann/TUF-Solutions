class StackQueue:
    def __init__(self):

        self.input_stack = []
        self.output_stack = []

    def push(self, x):

        self.input_stack.append(x)
    
    def transfer(self):

        if not self.output_stack:

            while self.input_stack:

                self.output_stack.append(self.input_stack.pop())



    def pop(self):

        self.transfer()

        if not self.output_stack:
            return -1
        
        return self.output_stack.pop()

        


    def peek(self):

        self.transfer()

        if not self.output_stack:
            return -1
        
        return self.output_stack[-1]
     

    def isEmpty(self):

        return not self.input_stack and not self.output_stack
