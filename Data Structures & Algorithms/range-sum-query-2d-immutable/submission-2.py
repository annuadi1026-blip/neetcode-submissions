class NumMatrix:


    def __init__(self, matrix: List[List[int]]):
        
        self.matrix=matrix
        rows = len(self.matrix)      
        cols = len(self.matrix[0]) 
        self.prefix_sum= [[0] * cols for _ in range(rows)]
        for i in range(rows):
            self.prefix_sum[i][0]=self.matrix[i][0]
            for j in range(1,cols):
                self.prefix_sum[i][j]+=self.prefix_sum[i][j-1]+self.matrix[i][j]
        



    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        total_sum=0
        for i in range(row1,row2+1):
            if col1==0:
                total_sum+=self.prefix_sum[i][col2]
            else:
                total_sum+=self.prefix_sum[i][col2]-self.prefix_sum[i][col1-1]

        return total_sum
    
        


        
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)