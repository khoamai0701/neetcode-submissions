class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        l = 0 
        r = rows * cols - 1
        
        while l <= r:
            mid = (r + l) // 2
            col = mid % cols
            row = mid // cols
            midVal = matrix[row][col]

            if target < midVal:
                r = mid - 1
            elif target > midVal:
                l = mid + 1
            else:
                return True
        return False
