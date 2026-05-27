from collections import deque
import networkx as nx

def dfs(grafo, nodo, visitados=None):
    if visitados is None:
        visitados = set()

    visitados.add(nodo)
    print(nodo)

    for vecino in grafo[nodo]:
        if vecino not in visitados:
            dfs(grafo, vecino, visitados)


def bfs(grafo, inicio):
    visitados = set()
    cola = deque([inicio])

    while cola:
        nodo = cola.popleft()

        if nodo not in visitados:
            print(nodo)
            visitados.add(nodo)

            for vecino in grafo[nodo]:
                cola.append(vecino)

grafo=nx.Graph()

grafo={
    "A":[],
    "B":["H"],
    "C":["R"],
    "D":["B","C"],
    "H":["A","D","T"],
    "R":["H"],
    "T":[]
}
g=input("grafo: ")
dfs(grafo, g)
print()
bfs(grafo, g)
print()

#g=input("grafo: ")
#
#grafo.add_node("A")
#grafo.add_node("B")
#grafo.add_node("C")
#grafo.add_node("D")
#grafo.add_node("H")
#grafo.add_node("R")
#grafo.add_node("T")
#
#grafo.add_edge("B", "H")
#grafo.add_edge("H", "A")
#grafo.add_edge("H", "T")
#grafo.add_edge("H", "D")
#grafo.add_edge("D", "C")
#grafo.add_edge("D", "B")
#grafo.add_edge("C", "R")
#grafo.add_edge("R", "H")
#
#print(nx.dfs_tree(grafo, g))
#print(nx.bfs_tree(grafo, g))
#
#print(grafo.nodes())
#print(grafo.edges())