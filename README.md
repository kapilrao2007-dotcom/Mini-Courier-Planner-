# Mini-Courier Planner

A Python prototype for parcel prioritization, vehicle packing and delivery route planning.

## Algorithms
- Merge Sort: sorts parcels by delivery deadline.
- 0/1 Knapsack (Dynamic Programming): selects a high-value set of parcels within vehicle capacity.
- Dijkstra: computes shortest paths on a weighted road graph.
- Nearest Neighbor TSP: builds a fast approximate delivery tour.

## Run locally
1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Create/activate a virtual environment (optional).
4. Install dependencies: `pip install -r requirements.txt`
5. Start dashboard: `streamlit run app.py`
6. Run correctness tests: `python testing/test_cases.py`

Default vehicle capacity is 10 kg. Sample parcel and road-network data are in `data/`.
Change the JSON files to test other scenarios.

## Submission
Upload the accompanying PDF report to Zosima, or push this complete folder to GitHub and submit the repository URL.
