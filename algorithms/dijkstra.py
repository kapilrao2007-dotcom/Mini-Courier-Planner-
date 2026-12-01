import heapq

def dijkstra(graph, source):
    """Shortest paths for a graph with non-negative edge weights."""
    distances = {node: float("inf") for node in graph}
    paths = {node: [] for node in graph}
    distances[source] = 0
    paths[source] = [source]
    heap = [(0, source)]
    while heap:
        dist, node = heapq.heappop(heap)
        if dist != distances[node]:
            continue
        for neighbor, weight in graph[node].items():
            new_dist = dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                paths[neighbor] = paths[node] + [neighbor]
                heapq.heappush(heap, (new_dist, neighbor))
    return distances, paths
