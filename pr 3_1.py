class MaxStack:
    def __init__(self):
        self.stack = []
        self.max_stack = []

    def push(self, x):
        self.stack.append(x)
        if not self.max_stack or x >= self.max_stack[-1]:
            self.max_stack.append(x)

    def pop(self):
        if not self.stack:
            return None
        val = self.stack.pop()
        if val == self.max_stack[-1]:
            self.max_stack.pop()
        return val

    def get_max(self):
        if not self.max_stack:
            return None
        return self.max_stack[-1]

if __name__ == "__main__":
    s = MaxStack()
    s.push(5)
    s.push(1)
    s.push(10)
    print(s.get_max())
    print(s.pop())
    print(s.get_max())
    print(s.pop())
    print(s.get_max())
