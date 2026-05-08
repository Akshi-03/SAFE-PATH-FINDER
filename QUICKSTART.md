# Quick Start Guide - Safe Finder Path Web App

## ⚡ 5-Minute Setup

### Step 1: Open Terminal/Command Prompt
Navigate to the project folder:
```bash
cd c:\Users\hp\OneDrive\documents\bov
```

### Step 2: Run Setup Script (Windows Only)
```bash
setup.bat
```

Or manually:
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### Step 3: Start the Application
```bash
python web_app.py
```

### Step 4: Open in Browser
Go to: **http://localhost:5000**

---

## 🎯 What You Can Do

### 1. **Create an Account**
- Click "Sign up here" on login page
- Enter: username, email, password
- Click "Sign Up"

### 2. **Login**
- Enter your credentials
- Click "Login"
- You're now on the Dashboard!

### 3. **Find Safe Paths** (Main Feature)
- Click "Find Path" in navigation
- Enter source area code (e.g., `81`)
- Enter destination area code (e.g., `82`)
- Click "Find Path"
- View results:
  - 🟢 **Safest route** (top result)
  - 🟡 **All alternatives** (sorted by safety)

### 4. **Explore Other Pages**
- **Dashboard**: Home/hub with overview
- **About**: Learn more about the service
- **Contact**: Send feedback or questions
- **Logout**: Exit your account

---

## 🗂️ What Was Created

### New Files
```
✅ web_app.py              - Main Flask application
✅ requirements.txt        - Python dependencies
✅ setup.bat              - Automated setup script
✅ app.html               - Dashboard page
✅ error.html             - Error page
✅ README.md              - Full documentation
✅ CONNECTIONS.md         - Technical connections guide
✅ QUICKSTART.md          - This file
```

### Updated Files
```
✅ index.html             - Beautiful login page
✅ register.html          - Modern registration
✅ find.html              - Improved path finder
✅ about.html             - Enhanced about page
✅ contact.html           - Better contact form
✅ pathfinder.html        - Upgraded interface
```

---

## 🏗️ Architecture

```
Browser (You)
    ↓
Flask Web App (web_app.py)
    ├─ Routes all pages
    ├─ Manages login/logout
    └─ Processes pathfinding
    ↓
Data & Logic
    ├─ Load safety scores (CSV)
    ├─ Load area mappings (JSON)
    ├─ Load route graph (JSON)
    └─ Find paths (Algorithm)
    ↓
Results
    └─ Display to user
```

---

## 🔑 Test Data

### Available Area Codes
```
1, 2, 3, 4, 5, 8, 16, 18, 32, 33, 34, 38, 43, 45, 49, 72, 75, 81, 82, 84, 100
```

### Try These Routes
```
Source: 81  →  Destination: 82
  Result: Multiple safe paths available

Source: 81  →  Destination: 33
  Result: Several alternative routes

Source: 16  →  Destination: 49
  Result: Find the safest connection
```

---

## 🎨 Features Included

✨ **Beautiful UI**
- Modern gradient colors (purple theme)
- Responsive design (works on mobile/tablet/desktop)
- Smooth animations & transitions
- Professional styling

🔐 **Security**
- User authentication system
- Session management
- Protected routes (login required)
- Form validation

📊 **Pathfinding**
- DFS algorithm for finding routes
- Real-time safety scoring
- Multiple route options
- Sorted by safety level

🌐 **Fully Connected**
- Navigation bar on all pages
- Consistent styling everywhere
- Smooth page transitions
- Form error handling

---

## 📋 Page Guide

| Page | URL | Purpose | Features |
|------|-----|---------|----------|
| Login | / | User authentication | Register link, error messages |
| Register | /register | Create account | Login link, form validation |
| Dashboard | /app | Home page | Overview, quick links, stats |
| Find Path | /find | Main feature | Find safe routes |
| Pathfinder | /pathfinder | Alt interface | PIN code input |
| About | /about | Information | Service details, features |
| Contact | /contact | Support | Send messages |

---

## 🔄 Typical User Journey

```
1. Load http://localhost:5000
   ↓ (You're on Login page)

2. Click "Sign up here"
   ↓ (Go to Register page)

3. Fill in details & sign up
   ↓ (Auto login & redirect)

4. See Dashboard
   ↓ (Click "Find Path")

5. Enter area codes & search
   ↓ (See results)

6. View safest & alternative routes
   ↓ (Can explore other pages)

7. Check About & Contact pages
   ↓ (Navigate via menu bar)

8. Logout when done
   ↓ (Return to login)
```

---

## 🚨 Troubleshooting

### Port 5000 Not Available
```bash
python web_app.py --port 5001
# Then visit http://localhost:5001
```

### Can't Find Data Files
Make sure these exist in the folder:
- `safety_data_updated.csv`
- `area_to_pin_mapping.json`
- `all_pincode_paths.json`

### Pages Not Displaying
1. Check Flask output in terminal
2. Look for error messages
3. Ensure HTML files are in `templates/` folder

### Login Not Working
- Username and password are simple (no actual database)
- Try username: "test", password: "test"
- Or create a new account

---

## 💡 Tips & Tricks

### Customize
Edit these in `web_app.py`:
```python
app.secret_key = 'your-secret-key'  # Change security key
app.run(debug=True, port=5000)      # Change port
```

### Add More Routes
Create new HTML in `templates/` and add:
```python
@app.route('/mypage')
@login_required
def mypage():
    return render_template('mypage.html')
```

### Try CLI Tools Too
```bash
# Command-line alternatives:
python app.py              # Area codes
python cli_pathfinder.py   # PIN codes
python cli_safe_pathfinder.py  # Safe paths
```

---

## 📞 Need Help?

1. **Check logs**: Look at terminal output
2. **Read README.md**: Full documentation
3. **Read CONNECTIONS.md**: Technical details
4. **Use contact form**: In the app itself

---

## 🎉 You're Ready!

Everything is set up and connected. Just run:
```bash
python web_app.py
```

Then visit **http://localhost:5000** and explore!

---

**Happy routing!** 🛡️ 🗺️
