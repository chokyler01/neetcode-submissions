class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l, r = 0, len(matrix)-1

        while l <= r :
            mid = (r + l) // 2
            if(target < matrix[mid][0]):
                r = mid - 1
            elif(target > matrix[mid][-1]):
                l = mid + 1
            else:
                x, y = 0, len(matrix[mid])-1
                while x <= y :
                    mid2 = (y + x) // 2
                    if(target < matrix[mid][mid2]):
                        y = mid2 - 1
                    elif(target > matrix[mid][mid2]):
                        x = mid2 + 1
                    else:
                        return True
                return False
            
        return False
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        