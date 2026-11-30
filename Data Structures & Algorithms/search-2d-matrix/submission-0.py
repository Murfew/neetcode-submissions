class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Do binary search to find the right row
        l, r = 0, len(matrix) - 1
        while l <= r:
            m = (r + l) // 2

            
            if target >= matrix[m][0] and target <= matrix[m][-1]:
                # Do binary search to find the right cell
                row = matrix[m]
                l, r = 0, len(row) - 1
                while l <= r:
                    m = (r + l) // 2

                    if target == row[m]:
                        return True
                    
                    if target < row[m]:
                        r = m - 1
                    else:
                        l = m + 1

                return False

            if target < matrix[m][0]:
                r = m - 1
            else:
                l = m + 1
            
        return False