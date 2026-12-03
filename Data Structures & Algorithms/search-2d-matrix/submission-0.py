class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        
        row_index = self._find_row(matrix, target)
        if row_index < 0:
            return False
        row = matrix[row_index]
        lo, hi = 0, len(row)-1
        
        while lo <= hi:
            mid = (hi - lo) // 2 + lo
            if row[mid] == target:
                return True
            elif row[mid] > target:
                hi = mid - 1
            else:
                lo = mid + 1
                
        return False
        
        
    def _find_row(self, matrix, target):
        lo, hi = 0, len(matrix)-1
        
        while lo <= hi:
            mid = (hi - lo) // 2 + lo
            mid_row = matrix[mid]
            if mid_row[0] <= target <= mid_row[-1]:
                return mid
            elif target > mid_row[0]:
                lo = mid + 1
            else:
                hi = mid - 1
        return False
                