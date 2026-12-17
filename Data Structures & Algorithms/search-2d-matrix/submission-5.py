class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        l, r = 0, rows * cols - 1

        while l <= r:
            m = (l + r) // 2
            row = m // cols
            col = m % cols
            midVal = matrix[row][col]

            if target < midVal:
                r = m - 1
            elif target > midVal:
                l = m + 1
            else:
                return True
        return False