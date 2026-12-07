class MinStack:

    def __init__(self):
        self.min_stack = []
        self.stack = [None] * 10
        self.size = 0



    def push(self, val: int) -> None:
        if(self.size >= len(self.stack)):
            self.stack = self.stack + ([None] * len(self.stack))
        self.stack[self.size] = val

        if not len(self.min_stack) or val <= self.min_stack[-1]: 
            self.min_stack.append(val)
        
        self.size += 1
        

    def pop(self) -> None:
        val = self.stack[self.size - 1]
        if (val == self.min_stack[-1]): 
            self.min_stack.pop()
        self.size -= 1
        

    def top(self) -> int:
        return self.stack[self.size - 1]
        

    def getMin(self) -> int:
        return self.min_stack[-1]
        
