import random
import sys
import time

# Obtener n desde argumento o usar valor por defecto
n = int(sys.argv[1]) if len(sys.argv) > 1 else 1024

A = [[random.random() for _ in range(n)] for _ in range(n)]
B = [[random.random() for _ in range(n)] for _ in range(n)]
C = [[0 for _ in range(n)] for _ in range(n)]

start = time.time()

for i in range(n):
    for j in range(n):
        for k in range(n):
            C[i][j] += A[i][k] * B[k][j]   # se mantiene el mismo método

end = time.time()

print(f"Python, Size={n}, Time={end - start:.6f}")

