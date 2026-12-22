class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        result = []
        top = 0
        bottom = len(matrix)-1
        left = 0
        right = len(matrix[0])-1
        while top < bottom and left < right:
            for i in range(left, right):
                result.append(matrix[top][i])
            for i in range(top, bottom):
                result.append(matrix[i][right])
            for i in range(right,left,-1):
                result.append(matrix[bottom][i])
            for i in range(bottom,top,-1):
                result.append(matrix[i][left])
            top+=1
            bottom-=1
            left+=1
            right-=1
        if top==bottom:
            while left<=right:
                result.append(matrix[top][left])
                left += 1
        if left==right:
            while top<=bottom:
                result.append(matrix[top][left])
                top+=1
        

        return result

        
        



        