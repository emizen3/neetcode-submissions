class MinStack:

    def __init__(self):
        self.stack = []
        self.length = 0
        self.minstack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.length == 0:
            self.minstack.append(val)
        elif self.length > 0:
            self.minstack.append(min(self.minstack[-1], val))
        self.length += 1
        

    def pop(self) -> None:
        if self.length > 0:
            self.stack.pop()
            self.length -= 1
            self.minstack.pop()

            
    def top(self) -> int:
        if self.length > 0:
            return self.stack[-1]

    def getMin(self) -> int:
        return self.minstack[-1]
                

