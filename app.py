import json
import time
import random
from pathlib import Path
import streamlit as st
import pandas as pd
from algorithms.merge_sort import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import dijkstra
from algorithms.tsp import nearest_neighbor_tsp

ROOT = Path(__file__).parent

@st.cache_data
def load_data():
    parcels = json.loads((ROOT / "data" / "parcels.json").read_text())
    graph = json.loads((ROOT / "data" / "locations.json").read_text())
    return parcels, graph

st.set_page_config(page_title="Mini Courier Planner", page_icon="🚚", layout="wide")
st.title("🚚 Mini-Courier Planner")
st.caption("Intelligent parcel prioritization, packing and delivery route planning")

parcels, graph = load_data()
capacity = st.sidebar.number_input("Vehicle capacity (kg)", min_value=1, max_value=1000, value=10)
st.sidebar.markdown("### Navigation")
page = st.sidebar.radio("Open section", ["Dashboard", "Parcel Prioritization", "Packing Optimizer", "Route Planner", "Performance"])

if page == "Dashboard":
    c1,c2,c3 = st.columns(3)
    c1.metric("Total parcels", len(parcels))
    c2.metric("Delivery locations", len(graph))
    c3.metric("Vehicle capacity", f"{capacity} kg")
    st.subheader("Parcel list")
    st.dataframe(pd.DataFrame(parcels), use_container_width=True)
    st.info("Workflow: Merge Sort → 0/1 Knapsack DP → Dijkstra shortest paths → Nearest Neighbor TSP.")

elif page == "Parcel Prioritization":
    st.subheader("Sort parcels by deadline (earliest first)")
    start = time.perf_counter()
    ordered = merge_sort(parcels, key=lambda p: p["deadline_hour"])
    elapsed = time.perf_counter() - start
    st.dataframe(pd.DataFrame(ordered), use_container_width=True)
    st.success(f"Merge Sort completed in {elapsed:.8f} seconds.")

elif page == "Packing Optimizer":
    st.subheader("0/1 Knapsack – choose parcels for one trip")
    st.write(f"Vehicle capacity: **{capacity} kg**. Value is the priority score.")
    start = time.perf_counter()
    chosen, total_weight, total_value, dp = knapsack(parcels, int(capacity))
    elapsed = time.perf_counter() - start
    st.dataframe(pd.DataFrame(chosen), use_container_width=True)
    a,b,c = st.columns(3)
    a.metric("Selected parcels", len(chosen))
    b.metric("Packed weight", f"{total_weight} kg")
    c.metric("Total priority value", total_value)
    st.caption(f"DP execution time: {elapsed:.8f} seconds")
    with st.expander("Show final DP row"):
        st.write(dp[-1])

elif page == "Route Planner":
    st.subheader("Shortest paths from warehouse")
    source = "Warehouse"
    rows = []
    for node in graph:
        distances, paths = dijkstra(graph, source)
        rows.append({"Destination": node, "Distance (km)": distances[node], "Path": " → ".join(paths[node])})
    st.dataframe(pd.DataFrame(rows), use_container_width=True)
    chosen, _, _, _ = knapsack(parcels, int(capacity))
    destinations = [p["location"] for p in chosen]
    if destinations:
        route, distance = nearest_neighbor_tsp(graph, source, destinations)
        st.subheader("Approximate delivery tour")
        st.markdown("**" + " → ".join(route) + "**")
        st.metric("Tour distance (km)", distance)
        st.caption("Nearest Neighbor is a heuristic; it gives a quick approximate tour, not a guaranteed optimal TSP solution.")
    else:
        st.warning("No parcels fit the selected vehicle capacity.")

else:
    st.subheader("Runtime experiment")
    sizes = [10, 50, 100, 250, 500]
    records = []
    for n in sizes:
        sample = [{"parcel_id": f"P{i}", "deadline_hour": random.randint(8, 20),
                   "weight": random.randint(1, 5), "value": random.randint(10, 100),
                   "location": "A"} for i in range(n)]
        t0 = time.perf_counter(); merge_sort(sample, key=lambda p: p["deadline_hour"]); sort_t = time.perf_counter()-t0
        t0 = time.perf_counter(); knapsack(sample, 30); dp_t = time.perf_counter()-t0
        records.append({"Input parcels": n, "Merge Sort (s)": sort_t, "Knapsack DP (s)": dp_t})
    df = pd.DataFrame(records)
    st.dataframe(df, use_container_width=True)
    st.line_chart(df.set_index("Input parcels"))
    st.caption("Runtime varies by machine and execution environment. These are measured values from the current run.")
