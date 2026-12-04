# Exercise 3:
#   Create a "wrapper class" for around numpy array for operations on matrices.

# code for the "wrapper class" borrowed from https://www.geeksforgeeks.org/python/wrapper-class-in-python/
#  and https://medium.com/python-for-everything/mastering-wrapper-classes-in-python-f083b4383d4a

import numpy as np

def decorator(cls):
  class wrapper:
    def __init__(self, x):
      self.wrap = cls(x)

    def __getattr__(self, name):
      return getattr(self.wrap, name)
        
  return wrapper

@decorator
class mymatrix:
  def __init__(self, size):
    self.size = size
    x = np.random.randint(1, 10, (size, size))
    self.matrix = np.full((size, size), x)

  def __add__(self, other):
    return np.add(self.matrix, other.matrix)

  def __mul__(self, other):
    return np.matmul(self.matrix, other.matrix)

  def __inverse__(self):
    return np.linalg.inv(self.matrix)

  def __determinant__(self):
    return np.linalg.det(self.matrix)

  def __eigenvalues__(self):
    return np.linalg.eigvals(self.matrix)

N = 4
akingmatrix = decorator(mymatrix)
matrix1 = akingmatrix(N) #creates a square matrix
matrix2 = akingmatrix(N)

print("Matrix 1: \n", matrix1.matrix)
print("Matrix 2: \n", matrix2.matrix)

print("Inverse of Matrix 1: \n", matrix1.__inverse__())
print("Determinant of Matrix 1: \n", matrix1.__determinant__())
print("Eigenvalues of Matrix 1: \n", matrix1.__eigenvalues__())
print("Sum of Matrices: \n", matrix1.__add__(matrix2))
print("Product of Matrices: \n", matrix1.__mul__(matrix2))