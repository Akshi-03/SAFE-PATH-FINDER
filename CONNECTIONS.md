# Safe Finder Path - Connection Guide

This document explains how all components of the Safe Finder Path application are connected.

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                      Web Browser                             │
│         User Interface (HTML + CSS + Jinja2)                 │
└────────────────┬──────────────────────────────────────────┬─┘
                 │                                          │
         HTTP Requests                            HTTP Responses
                 │                                          │
                 ▼                                          │
┌─────────────────────────────────────────────────────────────┐
│              Flask Web Application (web_app.py)              │
│  - Route handling                                             │
│  - Session management                                        │
│  - Request processing                                        │
└────────────────┬──────────────────────────────────────────┬─┘
                 │                                          │
                 ▼                                          │
┌─────────────────────────────────────────────────────────────┐
│           Pathfinding Logic & Data Processing                │
│  - find_all_paths() - DFS algorithm                          │
│  - load_data() - Load safety scores                          │
│  - load_graph() - Load route connectivity                    │
└────────────────┬──────────────────────────────────────────┬─┘
                 │                                          │
                 ▼                                          ▼
    ┌────────────────────────┐      ┌───────────────────────────┐
    │   Data Files (JSON)    │      │   Database (CSV)          │
    │ - Paths               │      │ - Safety Scores           │
    │ - Area-PIN Mapping    │      │ - Area Information        │
    └────────────────────────┘      └───────────────────────────┘
```

## 📡 Component Connections

### 1. **Frontend (HTML Pages)**

All HTML pages are connected through consistent navigation and form submissions:

```
index.html (Login)
    │
    ├─→ register.html (Registration)
    │
    └─→ POST /login ──┐
                      │
                      ▼
            session['user'] = username
                      │
                      ▼
              Redirect to /app
                      │
                      ▼
                Dashboard
                      │
        ┌─────────┬───────┬─────┐
        │         │       │     │
        ▼         ▼       ▼     ▼
      find.html about.html contact.html pathfinder.html
        │         │       │
        └─────────┴───────┘
            All require @login_required decorator
```

### 2. **Backend (Flask Routes)**

```
Flask Routes
├── GET /                    → Login page
├── POST /                   → Authentication
├── GET /register            → Registration form
├── POST /register           → Create user session
├── GET /app                 → Dashboard (protected)
├── GET /find                → Find path form (protected)
├── POST /find               → Process path request (protected)
├── GET /pathfinder          → Alt pathfinder (protected)
├── POST /pathfinder         → Process alt request (protected)
├── GET /about               → About page (protected)
├── GET /contact             → Contact form (protected)
├── POST /contact            → Process contact (protected)
├── POST /find_path          → API endpoint (protected)
└── GET /logout              → Clear session
```

### 3. **Data Flow for Finding Paths**

```
User Input (Source: 81, Destination: 82)
    │
    ▼
POST /find
    │
    ▼
Web App receives form data
    │
    ▼
Validate area codes exist
    ├─ Check in all_areas set
    └─ Check in area_to_pin mapping
    │
    ▼
Convert to PIN codes
    ├─ source_pin = area_to_pin["81"] = "500081"
    └─ dest_pin = area_to_pin["82"] = "500082"
    │
    ▼
Call find_all_paths(graph, "500081", "500082")
    │
    ├─ Use DFS algorithm
    ├─ Explore graph connections
    └─ Return all paths: [path1, path2, ...]
    │
    ▼
Score each path
    ├─ Get safety_dict values for each PIN
    ├─ Calculate mean score
    └─ Assign safety level (Safe/Moderate/Risky)
    │
    ▼
Sort by safety score (lowest = safest)
    │
    ▼
Return results object
    │
    ├─ result.best (safest route)
    └─ result.routes (all alternatives)
    │
    ▼
Render find.html with results
    │
    ▼
Display to user
```

### 4. **Data Structure Connections**

```
CSV (safety_data_updated.csv)
    │
    ├─ Read with pandas
    │
    ├─ Extract columns: area, outcome
    │
    ├─ Create area_scores dict
    │   └─ Key: area code (string)
    │   └─ Value: average outcome score
    │
    └─ Connect to area_to_pin
        │
        ├─ Key: area code (string)
        └─ Value: PIN code (string)
            │
            └─ Create safety_dict
                ├─ Key: PIN code (string)
                └─ Value: safety score (float)
```

```
JSON (all_pincode_paths.json)
    │
    ├─ Structure: {route_key: [[path1], [path2], ...]}
    │   └─ Example: {"501203_to_500081": [["501203", "500081"], ...]}
    │
    ├─ Process with load_graph()
    │
    └─ Create adjacency graph
        ├─ Key: PIN code (string)
        └─ Value: set of connected PINs
            │
            └─ Used by find_all_paths()
```

## 🔄 Session Flow

```
1. User Visits / (root)
   └─ Check if 'user' in session
      ├─ Yes → Redirect to /app (Dashboard)
      └─ No → Show login form

2. User Enters Credentials
   └─ POST to /login
      ├─ Validate username/password
      ├─ Set session['user'] = username
      └─ Redirect to /app

3. User On Protected Page
   └─ @login_required decorator
      ├─ Check if 'user' in session
      ├─ Yes → Allow access
      └─ No → Redirect to /login

4. User Clicks Logout
   └─ GET /logout
      ├─ session.clear()
      └─ Redirect to /login
```

## 🔗 Navigation Connections

### Main Navigation Bar (All Protected Pages)

```html
<nav>
  <a href="/app">Dashboard</a>
  <a href="/about">About</a>
  <a href="/find">Find Path</a>
  <a href="/contact">Contact</a>
  <a href="/logout">Logout</a>
</nav>
```

Each link connects to:
- `/app` → route_function dashboard()
- `/about` → route_function about()
- `/find` → route_function find()
- `/contact` → route_function contact()
- `/logout` → route_function logout()

## 📊 Form Submission Flow

### Find Path Form

```
find.html
    │
    ├─ Form: method="POST" action="/find"
    │
    ├─ Inputs:
    │   ├─ name="source" (area code)
    │   └─ name="destination" (area code)
    │
    └─ Button: submit
        │
        ▼
    find() route function
        │
        ├─ Extract form data:
        │   ├─ source_area = request.form.get('source')
        │   └─ destination_area = request.form.get('destination')
        │
        ├─ Validation (checks all_areas, area_to_pin)
        │
        ├─ Convert: area → PIN codes
        │
        ├─ Find paths: find_all_paths()
        │
        ├─ Score paths: calculate safety scores
        │
        └─ Render: render_template('find.html', result=result)
            │
            ▼
        find.html receives result
            │
            ├─ Check if result exists
            │
            ├─ Display result.best (safest)
            │
            └─ Display result.routes (alternatives)
```

### Contact Form

```
contact.html
    │
    ├─ Form: method="POST" action="/contact"
    │
    ├─ Inputs:
    │   ├─ name="name"
    │   ├─ name="email"
    │   ├─ name="subject"
    │   └─ name="message"
    │
    └─ Button: submit
        │
        ▼
    contact() route function
        │
        ├─ Extract form data
        │
        ├─ Validation (check all fields)
        │
        ├─ Process (save to DB in production)
        │
        └─ Render: render_template('contact.html', success=success_msg)
            │
            ▼
        contact.html receives success message
            │
            └─ Display: "Thank you for your message!"
```

## 🔐 Security Connections

```
User Input
    │
    ├─ Form submitted to Flask
    │
    ▼
@login_required decorator
    │
    ├─ Check session['user'] exists
    │
    ├─ If yes: Allow access
    │
    └─ If no: Redirect to login
        │
        ▼
    Form validation
        │
        ├─ Check required fields
        │
        ├─ Validate data types
        │
        └─ Process data
```

## 📱 Command-Line Tools Connection

While web_app.py is the main interface, alternative CLI tools are available:

```
CLI Tools
├── app.py
│   ├─ Input: area codes
│   ├─ Process: Same pathfinding logic
│   ├─ Output: Terminal results
│   └─ Use case: Quick testing, scripting
│
├── cli_pathfinder.py
│   ├─ Input: PIN codes
│   ├─ Process: Graph-based pathfinding
│   ├─ Output: Best route + alternatives
│   └─ Use case: Technical users
│
└── cli_safe_pathfinder.py
    ├─ Input: area codes
    ├─ Process: Area-based with mappings
    ├─ Output: Results with area display
    └─ Use case: User-friendly CLI
```

All CLI tools use the same:
- Data loading functions
- Pathfinding algorithms
- Safety scoring logic
- Data files (CSV, JSON)

## 🎯 Integration Points

### 1. **Templates & Routes**
- Each route corresponds to an HTML template
- Templates use Jinja2 syntax for dynamic content
- Forms post to corresponding routes

### 2. **Data & Logic**
- All routes share same data loading functions
- Pathfinding algorithm used by all interfaces
- Safety scores consistent across all apps

### 3. **Sessions & State**
- User session maintained across all protected routes
- Logout clears all session data
- Each request checks authentication

### 4. **Error Handling**
- Routes return error messages
- Templates display errors to users
- Error handler routes catch exceptions

## 🚀 Example Complete Flow

```
1. User goes to http://localhost:5000
   └─ Route: GET / → login()

2. Shows login.html
   └─ User enters username: "alice", password: "pass123"

3. User submits form
   └─ Route: POST / → login()
      └─ Set session['user'] = 'alice'
      └─ Redirect to /app

4. Shows app.html (Dashboard)
   └─ User clicks "Find Path"
   └─ Redirect to /find

5. Shows find.html
   └─ User enters:
      ├─ Source: 81
      └─ Destination: 82

6. User submits form
   └─ Route: POST /find → find()
      ├─ Validate areas: ✓
      ├─ Convert 81→500081, 82→500082
      ├─ Call find_all_paths()
      ├─ Score paths
      └─ Generate result object

7. Render find.html with results
   └─ Display:
      ├─ Safest path: 500081 → 500082 (Score: 146.5)
      ├─ Alt path 1: 500081 → 500016 → 500082 (Score: 148.0)
      └─ Alt path 2: 500081 → 500038 → 500016 → 500082 (Score: 148.5)

8. User clicks on other nav items
   └─ All navigation maintains session
   └─ Can access any protected page
   └─ Navigation bar follows user

9. User clicks Logout
   └─ Route: GET /logout → logout()
      ├─ session.clear()
      └─ Redirect to / (login page)

10. User is logged out
    └─ Any attempt to access /find, /about, etc.
    └─ Redirected to login page
```

## 📝 Summary of Connections

| Component | Connected To | Purpose |
|-----------|------------|---------|
| Web Browser | Flask App | User interface communication |
| HTML Pages | Flask Routes | Form submission & rendering |
| Flask Routes | Data Functions | Processing & analysis |
| Data Functions | CSV/JSON Files | Reading data |
| Sessions | Routes & Templates | Authentication state |
| Navigation Bar | All Routes | Page linking |
| Forms | Routes | Data submission |
| Templates | Jinja2 | Dynamic content |
| Pathfinding | Graph Data | Algorithm execution |
| Safety Scores | CSV Data | Scoring routes |

---

**Everything is connected through:**
1. **HTTP requests** (browser → server)
2. **Flask routes** (URL → function)
3. **Data loading** (files → memory)
4. **Session management** (authentication)
5. **Template rendering** (dynamic HTML)

This creates a unified, integrated web application experience!
