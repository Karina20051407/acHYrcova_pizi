import random

class Matrix:
    """Класс для работы с матрицами"""
    def __init__(self, rows, cols, start_volume=0, end_volume=100):
        self.rows = rows
        self.cols = cols  
        if start_volume == 0 and end_volume == 100:
            self.matrix = [random.randint(start_volume, end_volume) for _ in range(rows * cols)]
        else:
            self.matrix = [0 for _ in range(rows * cols)]

    def __str__(self):
        result = []
        for i in range(self.rows):
            row = [str(self._find_value(i, j)) for j in range(self.cols)]  
            result.append(' '.join(row))
        return '\n'.join(result)

    def insert_matrix(self, row, col, value):
        self.matrix[row * self.cols + col] = value  

    def _find_value(self, row, col):
        return self.matrix[row * self.cols + col]  

    def transponir(self):
        new_matrix = [0] * (self.rows * self.cols)
        for i in range(self.rows):
            for j in range(self.cols):
                new_matrix[j * self.rows + i] = self._find_value(i, j)
        self.matrix = new_matrix
        self.rows, self.cols = self.cols, self.rows  

    def norm(self, ntype="e"):
        if ntype == 'e':
            return self._evklid()
        elif ntype == '1':
            return self._max_sum_column()
        elif ntype == 'inf':
            return self._max_sum_rows()
        else:
            return "None type"

    def _max_sum_rows(self):
        maxi = 0
        for i in range(self.rows):
            row = [self.matrix[i * self.cols + j] for j in range(self.cols)]  
            if sum(row) > maxi:
                maxi = sum(row)
        return maxi

    def _max_sum_column(self):
        maxi = 0
        for j in range(self.cols):  # <-- cols
            col = [self.matrix[i * self.cols + j] for i in range(self.rows)]  
            if sum(col) > maxi:
                maxi = sum(col)
        return maxi

    def _evklid(self):
        return sum(x**2 for x in self.matrix) ** 0.5
