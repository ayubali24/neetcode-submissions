class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        targetList = []

        l, r = 0, len(matrix) - 1
        while l < r:
            mid = (l + r) // 2
            if target < matrix[mid][0]:
                r = mid - 1
            elif target > matrix[mid][-1]:
                l = mid + 1
            else:
                targetList = matrix[mid]
                break
        
        if not targetList:
            targetList = matrix[l]
        
        l, r = 0, len(targetList) - 1

        while l <= r:
            mid = (l + r) // 2
            if targetList[mid] == target:
                return True
            elif targetList[mid] > target:
                r = mid - 1
            else:
                l = mid + 1
        
        return False