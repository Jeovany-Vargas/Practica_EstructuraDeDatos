
# ARBOL BINARIO DE BUSQUEDA (BST)

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None

def insertar(raiz, valor):
    if raiz is None:
        return Nodo(valor)

    if valor < raiz.valor:
        raiz.izquierdo = insertar(raiz.izquierdo, valor)
    else:
        raiz.derecho = insertar(raiz.derecho, valor)

    return raiz

# Crear el arbol
raiz = None

for numero in [8, 3, 10, 1, 6]:
    raiz = insertar(raiz, numero)

print("Raiz:", raiz.valor)
print("Izquierdo:", raiz.izquierdo.valor)
print("Derecho:", raiz.derecho.valor)
