from algorithms.dijkstra import dijkstra

def nearest_neighbor_tsp(graph, start, destinations):
    """Build a closed approximate tour using nearest unvisited destination."""
    remaining = set(destinations)
    remaining.discard(start)
    route, total = [start], 0
    current = start
    while remaining:
        distances, paths = dijkstra(graph, current)
        nxt = min(remaining, key=lambda node: distances[node])
        if distances[nxt] == float("inf"):
            raise ValueError(f"No route from {current} to {nxt}")
        total += distances[nxt]
        route.extend(paths[nxt][1:])
        current = nxt
        remaining.remove(nxt)
    distances, paths = dijkstra(graph, current)
    if current != start:
        total += distances[start]
        route.extend(paths[start][1:])
    return route, total
