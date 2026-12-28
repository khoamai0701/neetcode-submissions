class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)
           

        for i, tmp in enumerate(temperatures):
            while stack and tmp > stack[-1][0]:
                stackT, stackInd = stack.pop()
                res[stackInd] = (i - stackInd)
                

            stack.append([tmp, i])

        return res