# dijkstra_realworld.py
# Shortest path finder (Google Maps style)
# by Qurrath Ul Aain

import heapq

def dijkstra(graph, source):
    dist = {node: float('inf') for node in graph}
    dist[source] = 0
    parent = {node: None for node in graph}
    pq = [(0, source)]

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
                heapq.heappush(pq, (dist[v], v))
    return dist, parent

# Example Graph - simulated city map
graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('C', 1), ('D', 5)],
    'C': [('D', 8), ('E', 10)],
    'D': [('E', 2), ('Z', 6)],
    'E': [('Z', 3)],
    'Z': []
}

source = 'A'
distances, parent = dijkstra(graph, source)

print(f"Shortest distances from {source}:")
for node in graph:
    print(f"{node} -> {distances[node]}")

def path_to(destination):
    path = []
    while destination:
        path.insert(0, destination)
        destination = parent[destination]
    return path

print("\nShortest Path to destination Z:")
print(" -> ".join(path_to('Z')))
