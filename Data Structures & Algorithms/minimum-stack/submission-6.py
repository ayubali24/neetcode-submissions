class MinStack:

    def __init__(self):
        self.stk = []
        self.minimum = []

    def push(self, val: int) -> None:
        self.stk.append(val)
        if not self.minimum:
            self.minimum.append(val)
        elif val <= self.minimum[-1]:
            self.minimum.append(val)

    def pop(self) -> None:
        val = self.stk.pop()
        if val == self.minimum[-1]:
            self.minimum.pop()


    def top(self) -> int:
        return self.stk[-1]

    def getMin(self) -> int:
        return self.minimum[-1]
