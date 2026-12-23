class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operands = {
            '+' : lambda a, b: a + b,
            '-' : lambda a, b: a - b,
            '*' : lambda a, b: a * b,
            '/' : lambda a, b: int(a / b)
        }
        res = []

        for ch in tokens:
            if res and ch == '+' or ch == '-' or ch == '*' or ch == '/':
                second = res.pop()
                first = res.pop()
                res.append(operands[ch](first, second))
            else:
                res.append(int(ch))
        return res[-1]