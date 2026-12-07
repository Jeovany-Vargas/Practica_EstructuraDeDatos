
# ARBOL BINARIO

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None

# Crear el arbol
raiz = Nodo(10)
raiz.izquierdo = Nodo(5)
raiz.derecho = Nodo(15)

# Mostrar los datos
print("Raiz:", raiz.valor)
print("Izquierdo:", raiz.izquierdo.valor)
print("Derecho:", raiz.derecho.valor)
