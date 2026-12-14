class MinStack:

    def __init__(self):
        self.size = 0
        self.arr, self.min_vales  = [], []
        

    def push(self, val: int) -> None:
        if not len(self.min_vales) or val <= self.min_vales[-1]:
            self.min_vales.append(val)
        self.size += 1
        self.arr.append(val)

    def pop(self) -> None:
        if not self.size:
            return 

        v = self.arr.pop()
        if len(self.min_vales) and v == self.min_vales[-1]: 
            self.min_vales.pop()
        self.size -= 1
        return v

    def top(self) -> int:
        return self.arr[self.size - 1] if self.size else None
        
        

    def getMin(self) -> int:
        return self.min_vales[-1] if len(self.min_vales) else None
        
