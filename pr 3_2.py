class ExpressionCalculator:
    def __init__(self):
        self.operators = {'+':1, '-':1, '*':2, '/':2, '^':3}

    def is_number(self, token):
        try:
            float(token)
            return True
        except:
            return False

    def infix_to_postfix(self, expr):
        stack = []
        output = []
        tokens = expr.replace('(',' ( ').replace(')',' ) ').split()
        for token in tokens:
            if self.is_number(token):
                output.append(token)
            elif token in self.operators:
                while (stack and stack[-1] in self.operators and
                       self.operators[token] <= self.operators[stack[-1]]):
                    output.append(stack.pop())
                stack.append(token)
            elif token == '(':
                stack.append(token)
            elif token == ')':
                while stack and stack[-1] != '(':
                    output.append(stack.pop())
                stack.pop()
        while stack:
            output.append(stack.pop())
        return output

    def eval_postfix(self, postfix):
        stack = []
        for token in postfix:
            if self.is_number(token):
                stack.append(float(token))
            else:
                b = stack.pop()
                a = stack.pop() if stack else 0
                if token == '+':
                    stack.append(a + b)
                elif token == '-':
                    stack.append(a - b)
                elif token == '*':
                    stack.append(a * b)
                elif token == '/':
                    if b == 0:
                        return "Ошибка: деление на ноль"
                    stack.append(a / b)
                elif token == '^':
                    stack.append(a ** b)
            print(stack)
        return stack[0] if stack else 0

    def calculate(self, expr):
        postfix = self.infix_to_postfix(expr)
        print(postfix)
        return self.eval_postfix(postfix)

if __name__ == "__main__":
    calc = ExpressionCalculator()
    expr = "-3 + 4 * (2 - 1)"
    print(calc.calculate(expr))
