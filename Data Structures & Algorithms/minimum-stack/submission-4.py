class MinStack:

    def __init__(self):
        self.stack = []
        self.currMin = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.currMin:
            self.currMin.append(val)
        else:
            self.currMin.append(min(val, self.currMin[-1]))
        

    def pop(self) -> None:
        self.stack.pop()
        self.currMin.pop()
    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.currMin[-1]
