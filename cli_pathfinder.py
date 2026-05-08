import pandas as pd
import json
from collections import deque

# ---------- Load Graph ----------
def load_graph():
    with open("all_pincode_paths.json") as f:
        path_data = json.load(f)

    graph = {}
    # path_data is a dictionary with route keys mapping to lists of paths
    for route_key, paths_list in path_data.items():
        for path in paths_list:
            # Extract consecutive node pairs from each path
            for i in range(len(path) - 1):
                src = str(path[i])
                tgt = str(path[i + 1])
                graph.setdefault(src, set()).add(tgt)
                graph.setdefault(tgt, set()).add(src)

    # Convert sets to lists for easier iteration
    return {k: list(v) for k, v in graph.items()}

# ---------- Load Safety Scores ----------
def load_safety_scores():
    df = pd.read_csv("safety_data_updated.csv")
    scores = {}

    for _, row in df.iterrows():
        area = str(int(row['area']))
        outcome = float(row['outcome'])
        
        if area not in scores:
            scores[area] = []
        scores[area].append(outcome)

    # Average multiple entries for same area
    return {k: sum(v)/len(v) for k, v in scores.items()}

# ---------- Find all paths ----------
def find_all_paths(graph, start, end, max_depth=6):
    queue = deque([[start]])
    paths = []

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == end:
            paths.append(path)
            continue

        if len(path) > max_depth:
            continue

        for neighbor in graph.get(node, []):
            if neighbor not in path:
                queue.append(path + [neighbor])

    return paths

# ---------- MAIN ----------
if __name__ == "__main__":
    source = input("Enter source PIN: ").strip()
    destination = input("Enter destination PIN: ").strip()

    graph = load_graph()
    safety_scores = load_safety_scores()

    # Try normal direction
    paths = find_all_paths(graph, source, destination)

    if not paths:
        # Try reverse direction if no paths found
        paths = find_all_paths(graph, destination, source)
        # reverse paths to go from source → destination
        paths = [list(reversed(p)) for p in paths]

    if not paths:
        print("❌ No paths found between given pins.")
        exit()

    results = []

    for path in paths:
        # Get safety scores for each PIN in path
        scores = [safety_scores.get(p, 150) for p in path]
        avg = round(sum(scores)/len(scores), 3)

        if avg < 145:
            code = "🟢 Safe"
        elif avg < 160:
            code = "🟡 Moderate"
        else:
            code = "🔴 Risky"

        results.append((path, avg, code))

    # Best path = minimum average safety score
    best = min(results, key=lambda x: x[1])

    print("\n✅ BEST ROUTE")
    print("Path:", " -> ".join(best[0]))
    print("Average Safety:", best[1])
    print("Status:", best[2])

    print("\n📍 ALL ROUTES")
    for r in results:
        print(r)
