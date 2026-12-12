class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        
        top = 0
        bottom = len(matrix)
        left = 0 
        right = len(matrix[0])

        rows = len(matrix)
        columns = len(matrix[0])

        res = []


        while top < bottom and left < right:
            # going right 
            for i in range(left, right):
                res.append(matrix[top][i])
            top += 1

            # going down
            for j in range(top, bottom):
                res.append(matrix[j][right - 1])
            right -= 1

            if top < bottom:
                # going left 
                for k in range(right - 1, left - 1, -1):
                    res.append(matrix[bottom - 1][k])
                bottom -= 1
            
            if left < right:
                # going up 
                for l in range(bottom - 1, top -1, -1):
                    res.append(matrix[l][left])
                left += 1 
            


        return res 