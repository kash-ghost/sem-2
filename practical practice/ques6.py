import numpy as np
matrix_a = np.array([[5, 10], 
                     [15, 20]])
matrix_b = np.array([[2, 4], 
                     [6, 8]])
addition_result=matrix_a+matrix_b
subtraction_result=matrix_a-matrix_b
multiplication_result=matrix_a*matrix_b
print("Matrix A:", matrix_a)
print("Matrix B:", matrix_b)
print("Element-wise Addition (A + B):",addition_result)
print("Element-wise Subtraction (A - B):",subtraction_result)
print("Element-wise Multiplication (A * B):",multiplication_result)