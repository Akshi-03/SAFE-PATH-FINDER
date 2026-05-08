# Safe Finder Path - Web Application

A comprehensive web application that helps users find safe routes between locations based on real safety data and pathfinding algorithms.

## 🚀 Features

- **User Authentication**: Secure login and registration system
- **Safe Route Finder**: Find the safest paths between two locations
- **Multiple Route Options**: View all possible routes with safety scores
- **Responsive Design**: Beautiful, modern UI that works on all devices
- **Real-time Data**: Uses actual safety scores and area connectivity data
- **Dashboard**: Personalized dashboard after login
- **Contact & Support**: Integrated contact form
- **About Section**: Learn more about the service

## 📁 Project Structure

```
bov/
├── web_app.py                 # Main Flask web application
├── app.py                      # Command-line pathfinder (alternative)
├── cli_pathfinder.py           # CLI version with PIN codes
├── cli_safe_pathfinder.py      # CLI version with area codes
├── templates/                  # HTML templates folder
│   ├── index.html             # Login page
│   ├── register.html          # Registration page
│   ├── app.html               # Dashboard
│   ├── find.html              # Find safe paths
│   ├── pathfinder.html        # Alternative pathfinder interface
│   ├── about.html             # About page
│   ├── contact.html           # Contact page
│   └── error.html             # Error page
├── safety_data_updated.csv    # Safety scores database
├── area_to_pin_mapping.json   # Area code to PIN mapping
├── all_pincode_paths.json     # Pre-computed paths between areas
└── README.md                  # This file
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.7+
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Create Virtual Environment

```bash
python -m venv .venv

# On Windows
.venv\Scripts\activate

# On macOS/Linux
source .venv/bin/activate
```

### Step 2: Install Dependencies

```bash
pip install flask pandas numpy scipy scikit-learn
```

### Step 3: Create Templates Folder

```bash
mkdir templates
```

### Step 4: Move HTML Files (if not already in templates)

All HTML files should be in the `templates/` folder:
- index.html
- register.html
- app.html
- find.html
- pathfinder.html
- about.html
- contact.html
- error.html

If they're in the root directory, move them to templates:
```bash
mv *.html templates/
```

## 🚀 Running the Application

### Web Application (Recommended)

```bash
python web_app.py
```

The application will start at `http://localhost:5000`

### Command-Line Tools (Alternative)

If you prefer command-line interfaces:

```bash
# Using area codes
python app.py

# Using PIN codes
python cli_pathfinder.py

# Safe pathfinder with area codes
python cli_safe_pathfinder.py
```

## 📖 How It Works

### 1. **Authentication**
   - Users can register or login with credentials
   - Session management keeps users logged in

### 2. **Dashboard**
   - Welcome page after login
   - Quick navigation to all features
   - Statistics about the service

### 3. **Finding Safe Paths**
   - Enter source and destination area codes
   - Algorithm finds all possible paths
   - Paths are scored based on safety metrics
   - Results show:
     - **Recommended Safest Path** (lowest risk)
     - **All Alternative Paths** with scores
     - **Safety Codes**:
       - 🟢 Safe (score < 145)
       - 🟡 Moderate (score 145-160)
       - 🔴 Risky (score > 160)

### 4. **Data Structure**

**Safety Scores**: Outcome values from CSV (130-170 range)
- Lower scores = Safer areas
- Higher scores = Riskier areas

**Area to PIN Mapping**: Converts user-friendly area codes to PIN codes
**Pre-computed Paths**: Graph of all possible routes between areas

## 🔗 Page Connections

```
Login/Register
    ↓
Dashboard (Home)
    ├── Find Path
    ├── About
    ├── Contact
    └── Logout
```

### Navigation Menu (All Authenticated Pages)
- Dashboard - Main hub
- About - Learn more
- Find Path - Main feature
- Contact - Get support
- Logout - Exit application

## 📊 API Endpoints

| Route | Method | Purpose |
|-------|--------|---------|
| `/` | GET, POST | Login page |
| `/register` | GET, POST | User registration |
| `/app` | GET | Dashboard |
| `/find` | GET, POST | Find safe paths |
| `/pathfinder` | GET, POST | Alternative pathfinder |
| `/about` | GET | About page |
| `/contact` | GET, POST | Contact form |
| `/find_path` | POST | API for pathfinding |
| `/logout` | GET | User logout |

## 🎨 UI/UX Features

- **Gradient Colors**: Modern purple gradient theme
- **Responsive Layout**: Works on desktop, tablet, mobile
- **Form Validation**: Client and server-side validation
- **Error Handling**: Clear error messages
- **Loading States**: Smooth transitions
- **Accessibility**: Semantic HTML, proper labels

## 🔐 Security Considerations

**Current Implementation** (Development):
- Simple session-based authentication
- Basic username/password validation

**For Production**:
- Use proper password hashing (bcrypt, argon2)
- Implement CSRF protection
- Use secure cookies (HttpOnly, Secure flags)
- Add rate limiting
- Implement 2FA
- Use HTTPS
- Validate all user inputs
- Add CORS headers if needed

## 🚦 Example Usage

### Web App Walkthrough

1. **Start the app**: `python web_app.py`
2. **Navigate to**: `http://localhost:5000`
3. **Register**: Create a new account
4. **Login**: Use your credentials
5. **Find Path**: 
   - Enter area code 81 as source
   - Enter area code 82 as destination
   - Click "Find Path"
6. **View Results**: See safest path and alternatives
7. **Explore**: Check About and Contact pages

### Command-Line Usage

```bash
# Run app.py
python app.py
# Enter source area code: 81
# Enter destination area code: 82
# View results with safety scores

# Or use PIN codes
python cli_pathfinder.py
# Enter source PIN: 500081
# Enter destination PIN: 500082
```

## 🐛 Troubleshooting

### Port 5000 Already in Use
```bash
python web_app.py --port 5001
```

### Module Not Found Error
```bash
pip install -r requirements.txt
# Or install individually
pip install flask pandas numpy
```

### CSV File Not Found
Ensure `safety_data_updated.csv` is in the same directory as the scripts.

### JSON Files Missing
Ensure these files exist in the project directory:
- `area_to_pin_mapping.json`
- `all_pincode_paths.json`

## 📝 Configuration

To change settings, edit `web_app.py`:

```python
app.secret_key = 'your-secret-key-change-this'  # Change this!
app.run(debug=True, host='0.0.0.0', port=5000)  # Change port if needed
```

## 🔄 Data Flow

```
User Input (Source, Destination)
    ↓
Area Code to PIN Conversion
    ↓
Graph Search (DFS Algorithm)
    ↓
Find All Possible Paths
    ↓
Calculate Safety Scores
    ↓
Rank by Safety
    ↓
Display Results
```

## 📚 Data Files Description

### safety_data_updated.csv
- Columns: area, sex ratio, r cases, crimes, wine shops, men literacy, porn access, psyco, desserted area, ring roads, slum areas, season, time of visit, outcome, class
- Outcome: Safety score (130-170)
- Used to calculate safety scores for each area

### area_to_pin_mapping.json
- Maps area codes (1-100) to PIN codes (500001-500100)
- Example: `{"81": "500081", "82": "500082"}`

### all_pincode_paths.json
- Pre-computed paths between areas
- Structure: Route key → List of paths
- Each path is a list of PIN codes

## 🤝 Contributing

To extend the application:

1. **Add new pages**: Create HTML in templates/
2. **Add new routes**: Create @app.route() in web_app.py
3. **Add new features**: Extend the Flask routes
4. **Improve styling**: Update CSS in HTML files

## 📞 Support

For issues or questions:
1. Check the Contact page in the app
2. Review error messages in browser console
3. Check Flask logs in terminal
4. Verify all data files are present

## 📄 License

This project is designed for educational and demonstration purposes.

## 🎯 Future Enhancements

- [ ] Real-time traffic updates
- [ ] User preferences and saved routes
- [ ] Mobile app version
- [ ] SMS/Email notifications
- [ ] Community safety reports
- [ ] Integration with maps API
- [ ] Advanced filtering options
- [ ] Route optimization algorithm
- [ ] User reviews and ratings
- [ ] Multi-language support

---

**Version**: 1.0  
**Last Updated**: April 2026  
**Author**: Safe Finder Path Team
