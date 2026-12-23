class Solution:
    def isValid(self, s: str) -> bool:
        brackets  = {'}' : '{', ']' : '[', ')' : '('}
        stack = []

        for ch in s:
            if ch == '}' or ch == ']' or ch == ')':
                #closing brace
                if not stack:
                     return False
                if stack and stack.pop() != brackets[ch]:
                    return False
            else:
                stack.append(ch)
        return not stack