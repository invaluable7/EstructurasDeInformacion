import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


grafo = {
    "BOG": ["MDE","SMR","CUC","BGA","ADZ","LET","CAL","PEI","MTR","BAQ","CTG"],
    "MDE": ["SMR", "CUC", "BGA", "BOG","ADZ", "CAL", "PEI", "MTR", "BAQ", "CTG"],
    "SMR": ["BOG","CAL","MDE"],
    "CUC": ["BOG", "BGA","MDE","CTG"],
    "BGA": ["BOG", "MDE","CTG","CUC"],
    "ADZ": ["BOG", "BAQ","MDE","CTG","CAL","PEI"],
    "LET": ["BOG"],
    "CAL": ["ADZ", "BOG","SMR","MDE","CTG","BAQ"],
    "PEI": ["ADZ", "BOG","MDE","CTG"],
    "MTR": ["BOG", "MDE"],
    "BAQ": ["CAL", "CTG","MDE","BOG","ADZ"],
    "CTG": ["PEI", "ADZ","CAL","MDE","BOG","BGA","CUC","BAQ"],
}


# CREAR GRAFO
G = nx.Graph()

for nodo, vecinos in grafo.items():
    for vecino in vecinos:
        G.add_edge(nodo, vecino)


# ---------------- DFS ----------------
def dfs(grafo, inicio):

    visitados = set()#conjunto
    recorrido = []

    def profundidad(nodo):

        visitados.add(nodo)
        recorrido.append(nodo)

        for vecino in grafo[nodo]:

            if vecino not in visitados:
                profundidad(vecino)

    profundidad(inicio)

    return recorrido


# ---------------- BFS ----------------
def bfs(grafo, inicio):

    visitados = set()
    cola = deque([inicio])
    recorrido = []

    visitados.add(inicio)

    while cola:

        nodo = cola.popleft()
        recorrido.append(nodo)

        for vecino in grafo[nodo]:

            if vecino not in visitados:

                visitados.add(vecino)
                cola.append(vecino)

    return recorrido


# NODO INICIAL
inicio = "BOG"


# EJECUTAR DFS Y BFS
print("Recorrido DFS:")
print(dfs(grafo, inicio))

print("\nRecorrido BFS:")
print(bfs(grafo, inicio))


nx.draw(G, with_labels=True) 
plt.show()