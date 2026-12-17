class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        l = 0 
        r = rows * cols - 1
        while l <= r:

            m = (r + l) // 2
            row = m // cols
            col = m % cols
            curr = matrix[row][col]
            if target > curr:
                l = m + 1
            elif target < curr:
                r = m - 1
            else:
                return True
        return False
