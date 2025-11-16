import heapq

def dijkstra(grafo, inicio):
    dist = {nodo: float("inf") for nodo in grafo}
    dist[inicio] = 0
    cola = [(0, inicio)]
    camino = {}

    while cola:
        (costo_actual, nodo) = heapq.heappop(cola)

        for vecino, peso in grafo[nodo]:
            nuevo_costo = costo_actual + peso
            if nuevo_costo < dist[vecino]:
                dist[vecino] = nuevo_costo
                camino[vecino] = nodo
                heapq.heappush(cola, (nuevo_costo, vecino))

    return dist, camino


grafo = {
    "A": [("B", 3), ("C", 1)],
    "B": [("D", 3)],
    "C": [("B", 1), ("D", 4)],
    "D": []
}

distancias, camino = dijkstra(grafo, "A")
print("Distancias:", distancias)
print("Camino:", camino)