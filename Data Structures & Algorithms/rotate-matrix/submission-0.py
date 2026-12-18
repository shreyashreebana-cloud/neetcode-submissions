class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        i=0
        j=0
        for i in range(len(matrix)):
            for j in range(i+1,len(matrix)):
                matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]
                
            matrix[i].reverse()
        print(matrix)   


        