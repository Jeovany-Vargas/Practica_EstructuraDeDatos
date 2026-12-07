
# ARBOL B (EJEMPLO DE NODO)

class NodoB:
    def __init__(self, valores=None):
        self.valores = valores or []
        self.hijos = []

# Crear un nodo
raiz = NodoB([10, 20, 30])

# Mostrar los valores
print("Valores del nodo:", raiz.valores)

# Agregar otro valor
raiz.valores.append(40)

print("Valores actualizados:", raiz.valores)
