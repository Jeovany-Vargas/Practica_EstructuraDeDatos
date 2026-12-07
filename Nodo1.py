
# ARBOL GENERAL

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.hijos = []

# Crear el arbol
raiz = Nodo("Escuela")

raiz.hijos.append(Nodo("Matematicas"))
raiz.hijos.append(Nodo("Programacion"))
raiz.hijos.append(Nodo("Diseño"))

# Mostrar los datos
print("Raiz:", raiz.valor)

for hijo in raiz.hijos:
    print("Hijo:", hijo.valor)
