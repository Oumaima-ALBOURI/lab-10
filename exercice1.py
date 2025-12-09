import numpy as np

A = np.array([10, 20, 30, 40, 50])
A_original = A.copy()

A[1:-1] = 0
print("A modifié :", A)

A = A_original
print("A restauré :", A)
