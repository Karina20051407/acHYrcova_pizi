from matrix import Matrix

class SquareMatrix(Matrix):
    def __init__(self, size):
        self.rows = size
        self.cols = size  
        self.matrix = [0 for _ in range(size * size)]

    def one_matrix_line(self):
        for i in range(self.rows):
            self.matrix[i * self.cols + i] = 1  

