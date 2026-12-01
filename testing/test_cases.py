import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from algorithms.merge_sort import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import dijkstra
from algorithms.tsp import nearest_neighbor_tsp

parcels = json.loads((root/"data"/"parcels.json").read_text())
graph = json.loads((root/"data"/"locations.json").read_text())

assert [p["deadline_hour"] for p in merge_sort(parcels, key=lambda x:x["deadline_hour"])] == sorted(p["deadline_hour"] for p in parcels)
chosen, weight, value, dp = knapsack(parcels, 10)
assert weight <= 10
dist, paths = dijkstra(graph, "Warehouse")
assert dist["A"] == 5 and paths["A"] == ["Warehouse", "A"]
route, length = nearest_neighbor_tsp(graph, "Warehouse", [p["location"] for p in chosen])
assert route[0] == "Warehouse" and route[-1] == "Warehouse"
print("All test cases passed.")
print("Selected:", [p["parcel_id"] for p in chosen], "Weight:", weight, "Value:", value)
print("Route:", " -> ".join(route), "Distance:", length, "km")
