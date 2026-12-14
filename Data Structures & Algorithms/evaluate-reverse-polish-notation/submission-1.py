import operator

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = {"+" : operator.add,
                    "-"  : operator.sub,
                    "*"  : operator.mul,
                    "/"  : lambda a, b: int(a / b)}
        stack = []
        res = 0
        
        for x in tokens:
            if x == "+" or x == "-" or x == "*" or x == "/":
                last = stack.pop()
                first = stack.pop()

                stack.append(operators[x](first, last))
            else:
                stack.append(int(x))
        return stack.pop()