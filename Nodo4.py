
# ARBOL AVL

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None
        self.altura = 1

def altura(nodo):
    if nodo is None:
        return 0
    return nodo.altura

def balance(nodo):
    if nodo is None:
        return 0
    return altura(nodo.izquierdo) - altura(nodo.derecho)

def rotar_derecha(y):
    x = y.izquierdo
    temporal = x.derecho

    x.derecho = y
    y.izquierdo = temporal

    y.altura = 1 + max(altura(y.izquierdo), altura(y.derecho))
    x.altura = 1 + max(altura(x.izquierdo), altura(x.derecho))

    return x

def rotar_izquierda(x):
    y = x.derecho
    temporal = y.izquierdo

    y.izquierdo = x
    x.derecho = temporal

    x.altura = 1 + max(altura(x.izquierdo), altura(x.derecho))
    y.altura = 1 + max(altura(y.izquierdo), altura(y.derecho))

    return y

def insertar(raiz, valor):
    if raiz is None:
        return Nodo(valor)

    if valor < raiz.valor:
        raiz.izquierdo = insertar(raiz.izquierdo, valor)
    elif valor > raiz.valor:
        raiz.derecho = insertar(raiz.derecho, valor)
    else:
        return raiz

    raiz.altura = 1 + max(altura(raiz.izquierdo), altura(raiz.derecho))

    equilibrio = balance(raiz)

    if equilibrio > 1 and valor < raiz.izquierdo.valor:
        return rotar_derecha(raiz)

    if equilibrio < -1 and valor > raiz.derecho.valor:
        return rotar_izquierda(raiz)

    if equilibrio > 1 and valor > raiz.izquierdo.valor:
        raiz.izquierdo = rotar_izquierda(raiz.izquierdo)
        return rotar_derecha(raiz)

    if equilibrio < -1 and valor < raiz.derecho.valor:
        raiz.derecho = rotar_derecha(raiz.derecho)
        return rotar_izquierda(raiz)

    return raiz

# Crear el arbol AVL
raiz = None

for numero in [10, 20, 30, 40, 50, 25]:
    raiz = insertar(raiz, numero)

print("Raiz equilibrada:", raiz.valor)
