"""
Flask Web Application for Safe Finder Path
Connects all HTML pages with the pathfinding backend
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import pandas as pd
import json
from typing import Dict, List
from functools import wraps
import os

# Create Flask app with custom template folder handling
template_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'templates')
if not os.path.exists(template_dir):
    template_dir = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__, template_folder=template_dir)
app.secret_key = 'safe-finder-path-secret-key-2024'

# ===== Load & Prepare Data =====
def load_data():
    """Load all data files"""
    df = pd.read_csv("safety_data_updated.csv")
    df["area"] = df["area"].astype(str)
    df["safety_score"] = df["outcome"]
    
    # Create area_code → safety_score dictionary
    area_scores = {}
    for area, score in zip(df["area"], df["safety_score"]):
        if area not in area_scores:
            area_scores[area] = []
        area_scores[area].append(score)
    
    safety_dict_by_area = {k: sum(v)/len(v) for k, v in area_scores.items()}
    
    # Load mappings
    with open("area_to_pin_mapping.json") as f:
        area_to_pin = json.load(f)
        pin_to_area = {v: k for k, v in area_to_pin.items()}
    
    # Create PIN-based safety dictionary
    safety_dict = {area_to_pin[area]: score for area, score in safety_dict_by_area.items() if area in area_to_pin}
    
    return safety_dict, area_to_pin, pin_to_area, safety_dict_by_area

# ===== Load Graph =====
def load_graph():
    """Load the pathfinding graph"""
    with open("all_pincode_paths.json") as f:
        path_data = json.load(f)
    
    graph = {}
    for route_key, paths_list in path_data.items():
        for path in paths_list:
            for i in range(len(path) - 1):
                src = str(path[i])
                tgt = str(path[i + 1])
                graph.setdefault(src, set()).add(tgt)
                graph.setdefault(tgt, set()).add(src)
    
    return {k: list(v) for k, v in graph.items()}

# ===== Pathfinding Algorithm =====
def find_all_paths(graph, start: str, end: str, path=None, visited=None):
    """Find all paths between start and end"""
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


def calculate_mean_safety(path):
    return sum(safety_dict[p] for p in path) / len(path)


def score_paths(routes):
    scored = []
    for path in routes:
        if all(p in safety_dict for p in path):
            mean_score = calculate_mean_safety(path)
            score_level = (
                "🟢 Safe" if mean_score < 145 else
                "🟡 Moderate" if mean_score < 160 else
                "🔴 Risky"
            )
            scored.append({
                "path": path,
                "mean_safety": round(mean_score, 3),
                "safety_code": score_level
            })
    return sorted(scored, key=lambda x: x["mean_safety"])


def select_safest_path(scored_paths):
    return scored_paths[0] if scored_paths else None

# Load data and graph at startup
safety_dict, area_to_pin, pin_to_area, safety_dict_by_area = load_data()
graph = load_graph()
all_pins = set(safety_dict.keys())
all_areas = set(safety_dict_by_area.keys())

# ===== Authentication Decorator =====
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ===== Routes =====

@app.route('/', methods=['GET', 'POST'])
def login():
    """Login page"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Simple authentication (in production, use proper password hashing)
        if username and password:
            session['user'] = username
            return redirect(url_for('dashboard'))
        return render_template('index.html', error='Invalid credentials')
    
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Registration page"""
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        if username and email and password:
            # In production, save to database
            session['user'] = username
            return redirect(url_for('dashboard'))
        return render_template('register.html', error='All fields required')
    
    return render_template('register.html')

@app.route('/app')
@login_required
def dashboard():
    """Dashboard/home page"""
    return render_template('app.html')

@app.route('/find', methods=['GET', 'POST'])
@login_required
def find():
    """Find safe path page"""
    result = None
    if request.method == 'POST':
        source_area = request.form.get('source', '').strip()
        destination_area = request.form.get('destination', '').strip()
        
        if source_area not in all_areas or destination_area not in all_areas:
            result = "Invalid source or destination area code."
        elif source_area not in area_to_pin or destination_area not in area_to_pin:
            result = "Source or destination area not in PIN mapping."
        else:
            source_pin = area_to_pin[source_area]
            destination_pin = area_to_pin[destination_area]
            
            all_routes = find_all_paths(graph, source_pin, destination_pin)
            
            if not all_routes:
                result = "No paths found between given area codes."
            else:
                scored_paths = score_paths(all_routes)
                if scored_paths:
                    result = {
                        "best": select_safest_path(scored_paths),
                        "routes": scored_paths
                    }
                else:
                    result = "No valid paths with complete safety data."
    
    return render_template('find.html', result=result)

@app.route('/pathfinder', methods=['GET', 'POST'])
@login_required
def pathfinder():
    """Pathfinder page (alternative interface)"""
    result = None
    if request.method == 'POST':
        source_pin = request.form.get('source', '').strip()
        destination_pin = request.form.get('destination', '').strip()
        
        if source_pin not in all_pins or destination_pin not in all_pins:
            result = "Invalid source or destination PIN."
        else:
            all_routes = find_all_paths(graph, source_pin, destination_pin)
            
            if not all_routes:
                result = "No paths found between given pins."
            else:
                scored_paths = score_paths(all_routes)
                if scored_paths:
                    result = {
                        "best": select_safest_path(scored_paths),
                        "routes": scored_paths
                    }
                else:
                    result = "No valid paths with complete safety data."
    
    return render_template('pathfinder.html', result=result)

@app.route('/about')
@login_required
def about():
    """About page"""
    return render_template('about.html')

@app.route('/contact', methods=['GET', 'POST'])
@login_required
def contact():
    """Contact page"""
    success = None
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')
        
        if name and email and subject and message:
            # In production, send email or save to database
            success = "Thank you for your message! We'll get back to you soon."
        else:
            return render_template('contact.html', error='All fields required')
    
    return render_template('contact.html', success=success)

@app.route('/find_path', methods=['POST'])
@login_required
def find_path_api():
    """API endpoint for finding paths"""
    source = request.form.get('source', '').strip()
    destination = request.form.get('destination', '').strip()
    
    if source not in all_areas or destination not in all_areas:
        return jsonify({"error": "Invalid source or destination"}), 400
    
    source_pin = area_to_pin[source]
    destination_pin = area_to_pin[destination]
    
    all_routes = find_all_paths(graph, source_pin, destination_pin)
    
    if not all_routes:
        return jsonify({"error": "No paths found"}), 404
    
    scored_paths = score_paths(all_routes)
    
    if not scored_paths:
        return jsonify({"error": "No valid paths"}), 404
    
    return jsonify({
        "best": select_safest_path(scored_paths),
        "routes": scored_paths
    })

@app.route('/logout')
def logout():
    """Logout"""
    session.clear()
    return redirect(url_for('login'))

# ===== Error Handlers =====

@app.errorhandler(404)
def not_found(error):
    """404 error handler"""
    return render_template('error.html', error="Page not found"), 404

@app.errorhandler(500)
def server_error(error):
    """500 error handler"""
    return render_template('error.html', error="Server error"), 500

# ===== Main =====

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
