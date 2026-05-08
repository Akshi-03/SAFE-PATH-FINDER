import pandas as pd
from typing import List, Dict
import json

# === Load & Prepare Data ===
df = pd.read_csv("safety_data_updated.csv")
df["area"] = df["area"].astype(str)  # Ensure area codes are strings

# Use outcome column as safety score
df["safety_score"] = df["outcome"]

# Create area_code → safety_score dictionary, averaging duplicate areas
area_scores = {}
for area, score in zip(df["area"], df["safety_score"]):
    if area not in area_scores:
        area_scores[area] = []
    area_scores[area].append(score)

safety_dict: Dict[str, float] = {k: sum(v)/len(v) for k, v in area_scores.items()}
all_areas = set(safety_dict.keys())

# Load area to PIN mapping
with open("area_to_pin_mapping.json") as f:
    area_to_pin = json.load(f)
    pin_to_area = {v: k for k, v in area_to_pin.items()}


# === Load Area Connectivity (Graph using PINs) ===
with open("all_pincode_paths.json") as f:
    path_data = json.load(f)

# Build undirected graph from dictionary of paths (using PIN codes)
graph = {}
for route_key, paths_list in path_data.items():
    for path in paths_list:
        for i in range(len(path) - 1):
            src, tgt = str(path[i]), str(path[i + 1])
            graph.setdefault(src, set()).add(tgt)
            graph.setdefault(tgt, set()).add(src)

# === Find all paths using DFS ===
def find_all_paths(graph, start: str, end: str, path=None, visited=None):
    if path is None:
        path = []
    if visited is None:
        visited = set()

    path = path + [start]
    visited.add(start)

    if start == end:
        return [path]

    paths = []
    for node in graph.get(start, []):
        if node not in visited:
            newpaths = find_all_paths(graph, node, end, path, visited.copy())
            for newpath in newpaths:
                paths.append(newpath)
    return paths

# === User Inputs ===
try:
    source_area = input("Enter source area code: ").strip()
    destination_area = input("Enter destination area code: ").strip()

    # Validate area codes
    if source_area not in all_areas or destination_area not in all_areas:
        print("❌ Invalid source or destination area code.")
    else:
        # Convert area codes to PIN codes for pathfinding
        source_pin = area_to_pin[source_area]
        destination_pin = area_to_pin[destination_area]

        # Find all paths using PIN codes
        all_routes_pins = find_all_paths(graph, source_pin, destination_pin)

        if not all_routes_pins:
            print("❌ No paths found between given area codes.")
        else:
            # Convert PIN paths back to area codes
            scored_paths = []
            for path_pins in all_routes_pins:
                # Convert PIN path to area path
                path_areas = [pin_to_area.get(p, p) for p in path_pins]
                
                if all(area in safety_dict for area in path_areas):
                    mean_score = sum(safety_dict[area] for area in path_areas) / len(path_areas)
                    score_level = (
                        "🟢 Safe" if mean_score < 145 else
                        "🟡 Moderate" if mean_score < 160 else
                        "🔴 Risky"
                    )
                    scored_paths.append({
                        "path": path_areas,
                        "mean_safety": round(mean_score, 3),
                        "safety_code": score_level
                    })

            if not scored_paths:
                print("❌ No valid paths with complete safety data.")
            else:
                scored_paths = sorted(scored_paths, key=lambda x: x["mean_safety"])

                print("\n✅ All Possible Routes:\n")
                for route in scored_paths:
                    print(f"Path: {' -> '.join(route['path'])}")
                    print(f"  ↳ Mean Safety Score: {route['mean_safety']} | Safety Code: {route['safety_code']}\n")

                print("✅ Recommended Safest Path:")
                best = scored_paths[0]
                print(f"Path: {' -> '.join(best['path'])}")
                print(f"Mean Safety Score: {best['mean_safety']} | Safety Code: {best['safety_code']}")

except ValueError:
    print("❌ Please enter valid area codes.")