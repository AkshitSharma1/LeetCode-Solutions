class NumMatrix:

    def __init__(self, matrix: list[list[int]]):
        self.prefix_sum = defaultdict(lambda: defaultdict(int)) #r,c
        prefix_sum = self.prefix_sum
        r = len(matrix)
        c = len(matrix[0])
        for i in range(r):
            for j in range(c):
                prefix_sum[i][j] = prefix_sum[i-1][j] + prefix_sum[i][j-1] -prefix_sum[i-1][j-1] + matrix[i][j]
        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        prefix_sum = self.prefix_sum
        return prefix_sum[row2][col2] - prefix_sum[row1-1][col2] - prefix_sum[row2][col1-1] + prefix_sum[row1-1][col1-1]
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)