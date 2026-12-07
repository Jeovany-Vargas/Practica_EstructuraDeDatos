
# ARBOL HEAP (MIN HEAP)

import heapq

numeros = [30, 10, 50, 20, 5]

# Crear el heap
heapq.heapify(numeros)

print("Numero menor:", numeros[0])

# Extraer los numeros
while numeros:
    print(heapq.heappop(numeros))
