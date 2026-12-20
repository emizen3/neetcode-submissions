class MinStack:

    def __init__(self):
        self.stack = []
        self.lowest = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.lowest) > 0:
            self.lowest.append(min(self.lowest[-1], val))
        else:
            self.lowest.append(val)

    def pop(self) -> None:
        self.stack = self.stack[:-1]
        self.lowest = self.lowest[:-1]

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.lowest[-1]