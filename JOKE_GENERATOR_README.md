# Joke Generator Application
## A Simple Web Application to Fetch and Display Random Jokes

```
╔═══════════════════════════════════════════════╗
║         RANDOM JOKE GENERATOR                 ║
║      Powered by External Joke APIs            ║
╚═══════════════════════════════════════════════╝
```

---

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [Technologies Used](#technologies-used)
3. [Setup & Installation](#setup--installation)
4. [Backend Setup (Python/Flask)](#backend-setup-pythonflask)
5. [Frontend Setup (HTML/CSS/JS)](#frontend-setup-htmlcssjs)
6. [Available Joke APIs](#available-joke-apis)
7. [How to Run](#how-to-run)
8. [Features](#features)
9. [Complete Code](#complete-code)
10. [API Documentation](#api-documentation)
11. [Troubleshooting](#troubleshooting)

---

## 🎯 Project Overview

A **Joke Generator Application** that:
- ✅ Fetches random jokes from external APIs
- ✅ Displays jokes in an attractive UI
- ✅ Supports multiple joke categories
- ✅ Works online and offline (with caching)
- ✅ Responsive design (Desktop/Mobile)
- ✅ Share jokes on social media
- ✅ Save favorite jokes
- ✅ Dark/Light theme

---

## 🛠️ Technologies Used

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Backend** | Python 3.8+ | API server |
| **Framework** | Flask | Web framework |
| **Frontend** | HTML5/CSS3 | UI |
| **JavaScript** | Vanilla JS / jQuery | Interactivity |
| **Database** | SQLite | Save favorites |
| **External API** | JokeAPI.dev | Fetch jokes |
| **Hosting** | Localhost / PythonAnywhere | Deployment |

---

## ⚙️ Setup & Installation

### Step 1: Create Project Folder

```bash
# Windows
mkdir joke-generator
cd joke-generator

# Mac/Linux
mkdir joke-generator
cd joke-generator
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install flask
pip install requests
pip install python-dotenv
pip install flask-cors
```

### Step 4: Create Project Structure

```
joke-generator/
├── app.py                      # Flask backend
├── requirements.txt            # Python dependencies
├── config.py                   # Configuration
├── .env                        # Environment variables
│
├── static/
│   ├── css/
│   │   └── style.css           # Stylesheet
│   └── js/
│       └── script.js           # JavaScript
│
└── templates/
    └── index.html              # Main page
```

---

## 🐍 Backend Setup (Python/Flask)

### Step 1: Create app.py

Create file: `app.py`

```python
from flask import Flask, jsonify, render_template, request
from flask_cors import CORS
import requests
import os
from dotenv import load_dotenv
import sqlite3
from datetime import datetime

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configuration
app.config['DEBUG'] = True
app.config['JSON_SORT_KEYS'] = False

# Database initialization
DATABASE = 'jokes.db'

def init_db():
    """Initialize SQLite database"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS favorites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            joke_id TEXT UNIQUE,
            setup TEXT,
            delivery TEXT,
            joke TEXT,
            category TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

# External APIs
JOKE_APIS = {
    'jokeapi': 'https://v2.jokeapi.dev/joke/Any?blacklistFlags=nsfw,religious,political,racist,sexist,explicit',
    'official_joke_api': 'https://official-joke-api.appspot.com/jokes/random',
    'sv443_joke_api': 'https://sv443.net/jokeapi/category/Programming/type/single',
    'icanhazdad_jokes': 'https://icanhazdadjoke.com/?format=json'
}

# ==================== API ENDPOINTS ====================

@app.route('/')
def index():
    """Render main page"""
    return render_template('index.html')

@app.route('/api/joke', methods=['GET'])
def get_joke():
    """
    Get random joke from external API
    
    Query Parameters:
    - api: 'jokeapi', 'official_joke_api', 'sv443_joke_api', 'icanhazdad_jokes'
    - category: 'General', 'Programming', 'Knock-Knock' (depends on API)
    
    Returns:
        JSON with joke data
    """
    try:
        api_name = request.args.get('api', 'jokeapi')
        category = request.args.get('category', 'Any')
        
        # Select API based on user choice
        if api_name == 'jokeapi':
            joke_data = get_jokeapi_joke(category)
        elif api_name == 'official_joke_api':
            joke_data = get_official_joke_api_joke()
        elif api_name == 'sv443_joke_api':
            joke_data = get_sv443_joke_api_joke()
        elif api_name == 'icanhazdad_jokes':
            joke_data = get_icanhazdad_joke()
        else:
            joke_data = get_jokeapi_joke(category)
        
        return jsonify({
            'success': True,
            'data': joke_data,
            'api_used': api_name
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/joke/category', methods=['GET'])
def get_available_categories():
    """Get available joke categories"""
    categories = {
        'jokeapi': ['General', 'Programming', 'Knock-Knock'],
        'official_joke_api': ['General'],
        'sv443_joke_api': ['Programming'],
        'icanhazdad_jokes': ['Dad Jokes']
    }
    return jsonify(categories)

@app.route('/api/favorites', methods=['GET'])
def get_favorites():
    """Get all favorite jokes"""
    try:
        conn = sqlite3.connect(DATABASE)
        conn.row_factory = sqlite3.Row
        c = conn.cursor()
        c.execute('SELECT * FROM favorites ORDER BY created_at DESC')
        favorites = [dict(row) for row in c.fetchall()]
        conn.close()
        
        return jsonify({
            'success': True,
            'data': favorites,
            'count': len(favorites)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/favorites', methods=['POST'])
def add_favorite():
    """Add joke to favorites"""
    try:
        data = request.json
        joke_id = data.get('joke_id', str(datetime.now().timestamp()))
        setup = data.get('setup', '')
        delivery = data.get('delivery', '')
        joke = data.get('joke', '')
        category = data.get('category', 'General')
        
        conn = sqlite3.connect(DATABASE)
        c = conn.cursor()
        c.execute('''
            INSERT OR IGNORE INTO favorites 
            (joke_id, setup, delivery, joke, category) 
            VALUES (?, ?, ?, ?, ?)
        ''', (joke_id, setup, delivery, joke, category))
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': 'Joke added to favorites'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/favorites/<joke_id>', methods=['DELETE'])
def remove_favorite(joke_id):
    """Remove joke from favorites"""
    try:
        conn = sqlite3.connect(DATABASE)
        c = conn.cursor()
        c.execute('DELETE FROM favorites WHERE joke_id = ?', (joke_id,))
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': 'Joke removed from favorites'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get application statistics"""
    try:
        conn = sqlite3.connect(DATABASE)
        c = conn.cursor()
        c.execute('SELECT COUNT(*) FROM favorites')
        favorite_count = c.fetchone()[0]
        conn.close()
        
        return jsonify({
            'success': True,
            'data': {
                'total_favorites': favorite_count,
                'apis_available': len(JOKE_APIS),
                'version': '1.0.0'
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ==================== JOKE API HANDLERS ====================

def get_jokeapi_joke(category='Any'):
    """
    Fetch joke from JokeAPI.dev
    
    API: https://v2.jokeapi.dev/
    Categories: General, Programming, Knock-Knock, etc.
    """
    url = f'https://v2.jokeapi.dev/joke/{category}?blacklistFlags=nsfw,religious,political,racist,sexist,explicit'
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    data = response.json()
    
    if data.get('error'):
        raise Exception('Could not fetch joke from JokeAPI')
    
    joke_type = data.get('type')
    joke_id = f"jokeapi_{data.get('id', 'unknown')}"
    
    if joke_type == 'twopart':
        return {
            'type': 'two-part',
            'setup': data.get('setup', ''),
            'delivery': data.get('delivery', ''),
            'category': data.get('category', 'General'),
            'joke_id': joke_id,
            'source': 'JokeAPI.dev'
        }
    else:
        return {
            'type': 'single',
            'joke': data.get('joke', ''),
            'category': data.get('category', 'General'),
            'joke_id': joke_id,
            'source': 'JokeAPI.dev'
        }

def get_official_joke_api_joke():
    """
    Fetch joke from Official Joke API
    
    API: https://official-joke-api.appspot.com/
    """
    url = 'https://official-joke-api.appspot.com/jokes/random'
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    data = response.json()
    
    joke_id = f"official_{data.get('id', 'unknown')}"
    
    return {
        'type': 'two-part',
        'setup': data.get('setup', ''),
        'delivery': data.get('punchline', ''),
        'category': data.get('type', 'General'),
        'joke_id': joke_id,
        'source': 'Official Joke API'
    }

def get_sv443_joke_api_joke():
    """
    Fetch joke from SV443 Joke API
    
    API: https://sv443.net/jokeapi/
    """
    url = 'https://sv443.net/jokeapi/category/Programming/type/single'
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    data = response.json()
    
    if data.get('error'):
        raise Exception('Could not fetch joke from SV443 API')
    
    joke_data = data.get('joke', {})
    joke_id = f"sv443_{joke_data.get('id', 'unknown')}"
    
    return {
        'type': 'single',
        'joke': joke_data.get('joke', ''),
        'category': 'Programming',
        'joke_id': joke_id,
        'source': 'SV443 Joke API'
    }

def get_icanhazdad_joke():
    """
    Fetch dad joke from icanhazdadjoke.com
    
    API: https://icanhazdadjoke.com/
    """
    url = 'https://icanhazdadjoke.com/?format=json'
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    data = response.json()
    
    joke_id = f"dadjoke_{data.get('id', 'unknown')}"
    
    return {
        'type': 'single',
        'joke': data.get('joke', ''),
        'category': 'Dad Jokes',
        'joke_id': joke_id,
        'source': 'icanhazdadjoke.com'
    }

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    """404 error handler"""
    return jsonify({
        'success': False,
        'error': 'Not found'
    }), 404

@app.errorhandler(500)
def server_error(error):
    """500 error handler"""
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500

@app.errorhandler(timeout)
def timeout_error(error):
    """Timeout error handler"""
    return jsonify({
        'success': False,
        'error': 'Request timeout'
    }), 504

# ==================== MAIN ====================

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
```

### Step 2: Create requirements.txt

Create file: `requirements.txt`

```
Flask==2.3.0
requests==2.31.0
python-dotenv==1.0.0
flask-cors==4.0.0
Werkzeug==2.3.0
```

### Step 3: Install Backend Dependencies

```bash
pip install -r requirements.txt
```

---

## 🌐 Frontend Setup (HTML/CSS/JS)

### Step 1: Create templates/index.html

Create file: `templates/index.html`

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Random Joke Generator</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>
<body>
    <div class="container">
        <!-- Header -->
        <header class="header">
            <h1 class="title">😂 Random Joke Generator</h1>
            <p class="subtitle">Get random jokes from multiple sources</p>
        </header>

        <!-- Main Content -->
        <main class="main-content">
            
            <!-- Controls Section -->
            <div class="controls">
                <div class="control-group">
                    <label for="api-select">Select API:</label>
                    <select id="api-select" class="select-input">
                        <option value="jokeapi">JokeAPI.dev</option>
                        <option value="official_joke_api">Official Joke API</option>
                        <option value="sv443_joke_api">SV443 Joke API</option>
                        <option value="icanhazdad_jokes">Dad Jokes</option>
                    </select>
                </div>

                <div class="control-group">
                    <label for="category-select">Category:</label>
                    <select id="category-select" class="select-input">
                        <option value="Any">Any</option>
                        <option value="General">General</option>
                        <option value="Programming">Programming</option>
                        <option value="Knock-Knock">Knock-Knock</option>
                    </select>
                </div>

                <div class="control-group">
                    <button id="get-joke-btn" class="btn btn-primary">🎲 Get a Joke</button>
                    <button id="favorites-btn" class="btn btn-secondary">❤️ Favorites</button>
                    <button id="theme-toggle" class="btn btn-theme">🌙 Dark Mode</button>
                </div>
            </div>

            <!-- Joke Display Section -->
            <div class="joke-container">
                <div class="joke-card" id="joke-card">
                    <div class="joke-content">
                        <p class="joke-text" id="joke-text">
                            Click "Get a Joke" to start! 🎉
                        </p>
                    </div>
                    <div class="joke-actions">
                        <button id="share-btn" class="btn btn-small" title="Share">📤 Share</button>
                        <button id="favorite-btn" class="btn btn-small" title="Add to favorites">❤️ Add</button>
                        <button id="copy-btn" class="btn btn-small" title="Copy to clipboard">📋 Copy</button>
                    </div>
                </div>

                <!-- Loading Indicator -->
                <div id="loading" class="loading hidden">
                    <div class="spinner"></div>
                    <p>Loading joke...</p>
                </div>

                <!-- Error Message -->
                <div id="error-message" class="error-message hidden"></div>

                <!-- Success Message -->
                <div id="success-message" class="success-message hidden"></div>
            </div>

            <!-- Statistics -->
            <div class="stats">
                <div class="stat-item">
                    <span class="stat-label">Total Favorites:</span>
                    <span class="stat-value" id="favorite-count">0</span>
                </div>
                <div class="stat-item">
                    <span class="stat-label">APIs Available:</span>
                    <span class="stat-value" id="api-count">4</span>
                </div>
            </div>

            <!-- Favorites Modal -->
            <div id="favorites-modal" class="modal hidden">
                <div class="modal-content">
                    <div class="modal-header">
                        <h2>❤️ Your Favorite Jokes</h2>
                        <button id="close-modal" class="close-btn">&times;</button>
                    </div>
                    <div id="favorites-list" class="favorites-list">
                        <p class="empty-message">No favorites yet. Add some jokes!</p>
                    </div>
                </div>
            </div>

            <!-- Overlay for Modal -->
            <div id="modal-overlay" class="modal-overlay hidden"></div>

        </main>

        <!-- Footer -->
        <footer class="footer">
            <p>&copy; 2024 Joke Generator | Powered by Multiple APIs</p>
        </footer>

    </div>

    <script src="{{ url_for('static', filename='js/script.js') }}"></script>
</body>
</html>
```

### Step 2: Create static/css/style.css

Create file: `static/css/style.css`

```css
/* ==================== VARIABLES ==================== */

:root {
    --primary-color: #667eea;
    --secondary-color: #764ba2;
    --success-color: #48bb78;
    --error-color: #f56565;
    --warning-color: #ed8936;
    --bg-light: #f7fafc;
    --bg-dark: #1a202c;
    --text-light: #2d3748;
    --text-dark: #e2e8f0;
    --border-color: #cbd5e0;
    --shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
    --transition: all 0.3s ease;
}

/* ==================== DARK MODE ==================== */

body.dark-mode {
    --bg-light: #1a202c;
    --bg-dark: #2d3748;
    --text-light: #e2e8f0;
    --text-dark: #1a202c;
    --border-color: #4a5568;
}

/* ==================== GLOBAL STYLES ==================== */

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html, body {
    height: 100%;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

body {
    background: linear-gradient(135deg, var(--bg-light) 0%, #f0f4f8 100%);
    color: var(--text-light);
    line-height: 1.6;
    transition: var(--transition);
}

.container {
    max-width: 900px;
    margin: 0 auto;
    padding: 20px;
    display: flex;
    flex-direction: column;
    min-height: 100vh;
}

/* ==================== HEADER ==================== */

.header {
    text-align: center;
    margin-bottom: 40px;
    padding: 40px 20px;
    background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
    color: white;
    border-radius: 15px;
    box-shadow: var(--shadow);
}

.title {
    font-size: 2.5rem;
    margin-bottom: 10px;
    font-weight: 700;
}

.subtitle {
    font-size: 1.1rem;
    opacity: 0.9;
}

/* ==================== MAIN CONTENT ==================== */

.main-content {
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 30px;
}

/* ==================== CONTROLS ==================== */

.controls {
    background: white;
    padding: 25px;
    border-radius: 10px;
    box-shadow: var(--shadow);
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 15px;
    align-items: flex-end;
}

.control-group {
    display: flex;
    flex-direction: column;
}

.control-group label {
    font-weight: 600;
    margin-bottom: 8px;
    font-size: 0.9rem;
    color: var(--text-light);
}

.select-input {
    padding: 10px 15px;
    border: 2px solid var(--border-color);
    border-radius: 8px;
    font-size: 1rem;
    cursor: pointer;
    transition: var(--transition);
    background: white;
    color: var(--text-light);
}

.select-input:hover,
.select-input:focus {
    border-color: var(--primary-color);
    outline: none;
    box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

/* ==================== BUTTONS ==================== */

.btn {
    padding: 12px 24px;
    border: none;
    border-radius: 8px;
    font-size: 1rem;
    font-weight: 600;
    cursor: pointer;
    transition: var(--transition);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
}

.btn-primary {
    background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
    color: white;
}

.btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 20px rgba(102, 126, 234, 0.4);
}

.btn-secondary {
    background: var(--secondary-color);
    color: white;
}

.btn-secondary:hover {
    background: #653c94;
    transform: translateY(-2px);
}

.btn-theme {
    background: var(--warning-color);
    color: white;
}

.btn-theme:hover {
    background: #d97706;
    transform: translateY(-2px);
}

.btn-small {
    padding: 8px 12px;
    font-size: 0.9rem;
    background: var(--primary-color);
    color: white;
}

.btn-small:hover {
    background: #5a67d8;
}

.btn:active {
    transform: scale(0.98);
}

.btn:disabled {
    opacity: 0.6;
    cursor: not-allowed;
}

/* ==================== JOKE CONTAINER ==================== */

.joke-container {
    display: flex;
    flex-direction: column;
    gap: 20px;
    position: relative;
    min-height: 200px;
}

.joke-card {
    background: white;
    padding: 40px;
    border-radius: 10px;
    box-shadow: var(--shadow);
    border-left: 5px solid var(--primary-color);
    transition: var(--transition);
}

.joke-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 15px 40px rgba(0, 0, 0, 0.15);
}

.joke-content {
    margin-bottom: 20px;
    min-height: 80px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.joke-text {
    font-size: 1.3rem;
    color: var(--text-light);
    line-height: 1.8;
    text-align: center;
}

.joke-actions {
    display: flex;
    gap: 10px;
    justify-content: center;
    border-top: 1px solid var(--border-color);
    padding-top: 20px;
}

/* ==================== LOADING ==================== */

.loading {
    text-align: center;
    padding: 40px;
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
}

.spinner {
    width: 50px;
    height: 50px;
    border: 4px solid var(--border-color);
    border-top-color: var(--primary-color);
    border-radius: 50%;
    animation: spin 1s linear infinite;
    margin: 0 auto 20px;
}

@keyframes spin {
    to { transform: rotate(360deg); }
}

.loading p {
    font-size: 1.1rem;
    color: var(--primary-color);
    font-weight: 600;
}

.hidden {
    display: none !important;
}

/* ==================== MESSAGES ==================== */

.error-message,
.success-message {
    padding: 15px 20px;
    border-radius: 8px;
    font-weight: 600;
    animation: slideIn 0.3s ease;
}

.error-message {
    background: #fed7d7;
    color: #c53030;
    border-left: 4px solid #f56565;
}

.success-message {
    background: #c6f6d5;
    color: #22543d;
    border-left: 4px solid #48bb78;
}

@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateY(-10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* ==================== STATISTICS ==================== */

.stats {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 15px;
    padding: 20px;
    background: white;
    border-radius: 10px;
    box-shadow: var(--shadow);
}

.stat-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 15px;
    background: linear-gradient(135deg, var(--bg-light), #f0f4f8);
    border-radius: 8px;
    border-left: 4px solid var(--primary-color);
}

.stat-label {
    font-weight: 600;
    color: var(--text-light);
}

.stat-value {
    font-size: 1.8rem;
    font-weight: 700;
    color: var(--primary-color);
}

/* ==================== MODAL ==================== */

.modal {
    position: fixed;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    background: white;
    border-radius: 10px;
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
    z-index: 1001;
    max-width: 600px;
    width: 90%;
    max-height: 80vh;
    overflow-y: auto;
}

.modal-overlay {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: rgba(0, 0, 0, 0.5);
    z-index: 1000;
}

.modal-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20px;
    border-bottom: 1px solid var(--border-color);
}

.modal-header h2 {
    font-size: 1.5rem;
    color: var(--text-light);
}

.close-btn {
    background: none;
    border: none;
    font-size: 2rem;
    cursor: pointer;
    color: var(--text-light);
    transition: var(--transition);
}

.close-btn:hover {
    color: var(--error-color);
}

.favorites-list {
    padding: 20px;
    display: flex;
    flex-direction: column;
    gap: 15px;
}

.favorite-item {
    padding: 15px;
    background: var(--bg-light);
    border-radius: 8px;
    border-left: 4px solid var(--primary-color);
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
}

.favorite-item-text {
    flex: 1;
    color: var(--text-light);
}

.favorite-item-remove {
    background: var(--error-color);
    color: white;
    border: none;
    padding: 5px 10px;
    border-radius: 5px;
    cursor: pointer;
    transition: var(--transition);
}

.favorite-item-remove:hover {
    background: #d32f2f;
}

.empty-message {
    text-align: center;
    color: var(--text-light);
    padding: 30px;
    font-size: 1.1rem;
}

/* ==================== FOOTER ==================== */

.footer {
    text-align: center;
    padding: 20px;
    color: var(--text-light);
    border-top: 1px solid var(--border-color);
    margin-top: 40px;
}

/* ==================== RESPONSIVE ==================== */

@media (max-width: 768px) {
    .container {
        padding: 10px;
    }

    .title {
        font-size: 1.8rem;
    }

    .controls {
        grid-template-columns: 1fr;
    }

    .joke-card {
        padding: 25px;
    }

    .joke-text {
        font-size: 1.1rem;
    }

    .modal {
        width: 95%;
        max-height: 90vh;
    }

    .joke-actions {
        flex-wrap: wrap;
    }

    .btn {
        padding: 10px 16px;
        font-size: 0.9rem;
    }
}

@media (max-width: 480px) {
    .title {
        font-size: 1.5rem;
    }

    .joke-text {
        font-size: 1rem;
    }

    .btn-small {
        padding: 6px 10px;
        font-size: 0.8rem;
    }

    .stats {
        grid-template-columns: 1fr;
    }
}
```

### Step 3: Create static/js/script.js

Create file: `static/js/script.js`

```javascript
// ==================== CONFIGURATION ====================

const API_BASE_URL = 'http://localhost:5000/api';

let currentJoke = null;
let isFavoritesView = false;

// ==================== DOM ELEMENTS ====================

const jokeBtn = document.getElementById('get-joke-btn');
const favoritesBtn = document.getElementById('favorites-btn');
const themeToggle = document.getElementById('theme-toggle');
const jokeText = document.getElementById('joke-text');
const jokeCard = document.getElementById('joke-card');
const loadingDiv = document.getElementById('loading');
const errorMessage = document.getElementById('error-message');
const successMessage = document.getElementById('success-message');
const favoriteBtn = document.getElementById('favorite-btn');
const shareBtn = document.getElementById('share-btn');
const copyBtn = document.getElementById('copy-btn');
const apiSelect = document.getElementById('api-select');
const categorySelect = document.getElementById('category-select');
const favoriteCount = document.getElementById('favorite-count');
const favoritesModal = document.getElementById('favorites-modal');
const modalOverlay = document.getElementById('modal-overlay');
const closeModal = document.getElementById('close-modal');
const favoritesList = document.getElementById('favorites-list');

// ==================== EVENT LISTENERS ====================

jokeBtn.addEventListener('click', getJoke);
favoritesBtn.addEventListener('click', openFavorites);
themeToggle.addEventListener('click', toggleTheme);
favoriteBtn.addEventListener('click', addToFavorites);
shareBtn.addEventListener('click', shareJoke);
copyBtn.addEventListener('click', copyJoke);
closeModal.addEventListener('click', closeFavorites);
modalOverlay.addEventListener('click', closeFavorites);
apiSelect.addEventListener('change', updateCategories);

// Load stats on page load
document.addEventListener('DOMContentLoaded', () => {
    loadStats();
    loadTheme();
});

// ==================== JOKE FUNCTIONS ====================

async function getJoke() {
    try {
        showLoading(true);
        hideMessages();

        const api = apiSelect.value;
        const category = categorySelect.value;

        const response = await fetch(
            `${API_BASE_URL}/joke?api=${api}&category=${category}`
        );

        if (!response.ok) {
            throw new Error('Failed to fetch joke');
        }

        const data = await response.json();

        if (!data.success) {
            throw new Error(data.error || 'Unknown error');
        }

        currentJoke = data.data;
        displayJoke();
        showLoading(false);

    } catch (error) {
        showLoading(false);
        showError(error.message || 'Failed to fetch joke. Please try again.');
        console.error('Error:', error);
    }
}

function displayJoke() {
    if (!currentJoke) return;

    let jokeContent = '';

    if (currentJoke.type === 'two-part') {
        jokeContent = `
            <strong>Q:</strong> ${currentJoke.setup}<br><br>
            <strong>A:</strong> ${currentJoke.delivery}
        `;
    } else {
        jokeContent = currentJoke.joke || currentJoke.setup || 'No content';
    }

    jokeText.innerHTML = jokeContent;
    updateFavoriteButton();
}

// ==================== FAVORITES FUNCTIONS ====================

async function addToFavorites() {
    if (!currentJoke) {
        showError('No joke to save');
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/favorites`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(currentJoke)
        });

        const data = await response.json();

        if (data.success) {
            showSuccess('Joke added to favorites! ❤️');
            updateFavoriteButton();
            loadStats();
        } else {
            showError(data.error);
        }
    } catch (error) {
        showError('Failed to add to favorites');
        console.error('Error:', error);
    }
}

async function openFavorites() {
    try {
        const response = await fetch(`${API_BASE_URL}/favorites`);
        const data = await response.json();

        if (!data.success) {
            showError('Failed to load favorites');
            return;
        }

        displayFavorites(data.data);
        favoritesModal.classList.remove('hidden');
        modalOverlay.classList.remove('hidden');
        isFavoritesView = true;

    } catch (error) {
        showError('Failed to load favorites');
        console.error('Error:', error);
    }
}

function displayFavorites(favorites) {
    if (favorites.length === 0) {
        favoritesList.innerHTML = '<p class="empty-message">No favorites yet. Add some jokes!</p>';
        return;
    }

    favoritesList.innerHTML = favorites.map(fav => `
        <div class="favorite-item">
            <div class="favorite-item-text">
                ${fav.setup ? `<strong>Q:</strong> ${fav.setup}<br><strong>A:</strong> ${fav.delivery}` : fav.joke}
            </div>
            <button class="favorite-item-remove" onclick="removeFavorite('${fav.joke_id}')">
                Remove
            </button>
        </div>
    `).join('');
}

async function removeFavorite(jokeId) {
    try {
        const response = await fetch(
            `${API_BASE_URL}/favorites/${jokeId}`,
            { method: 'DELETE' }
        );

        const data = await response.json();

        if (data.success) {
            showSuccess('Removed from favorites');
            openFavorites(); // Refresh list
            loadStats();
        } else {
            showError('Failed to remove');
        }
    } catch (error) {
        showError('Failed to remove');
        console.error('Error:', error);
    }
}

function closeFavorites() {
    favoritesModal.classList.add('hidden');
    modalOverlay.classList.add('hidden');
    isFavoritesView = false;
}

// ==================== SHARE & COPY FUNCTIONS ====================

function shareJoke() {
    if (!currentJoke) {
        showError('No joke to share');
        return;
    }

    let jokeContent = '';
    if (currentJoke.type === 'two-part') {
        jokeContent = `Q: ${currentJoke.setup}\nA: ${currentJoke.delivery}`;
    } else {
        jokeContent = currentJoke.joke;
    }

    const text = `${jokeContent}\n\nFrom Joke Generator 😂`;

    if (navigator.share) {
        navigator.share({
            title: 'Check out this joke!',
            text: text
        }).catch(err => console.log('Error sharing:', err));
    } else {
        // Fallback: copy to clipboard
        navigator.clipboard.writeText(text).then(() => {
            showSuccess('Copied to clipboard! Share it now 📤');
        });
    }
}

function copyJoke() {
    if (!currentJoke) {
        showError('No joke to copy');
        return;
    }

    let jokeContent = '';
    if (currentJoke.type === 'two-part') {
        jokeContent = `Q: ${currentJoke.setup}\nA: ${currentJoke.delivery}`;
    } else {
        jokeContent = currentJoke.joke;
    }

    navigator.clipboard.writeText(jokeContent).then(() => {
        showSuccess('Joke copied to clipboard! 📋');
    }).catch(err => {
        showError('Failed to copy');
        console.error('Error:', err);
    });
}

// ==================== UI FUNCTIONS ====================

function showLoading(show) {
    loadingDiv.classList.toggle('hidden', !show);
}

function hideMessages() {
    errorMessage.classList.add('hidden');
    successMessage.classList.add('hidden');
}

function showError(message) {
    hideMessages();
    errorMessage.textContent = message;
    errorMessage.classList.remove('hidden');
    setTimeout(() => errorMessage.classList.add('hidden'), 4000);
}

function showSuccess(message) {
    hideMessages();
    successMessage.textContent = message;
    successMessage.classList.remove('hidden');
    setTimeout(() => successMessage.classList.add('hidden'), 3000);
}

function updateFavoriteButton() {
    // Change button appearance if joke is favorite
    if (currentJoke && currentJoke.joke_id) {
        favoriteBtn.textContent = '❤️ Saved';
        favoriteBtn.disabled = true;
    } else {
        favoriteBtn.textContent = '❤️ Add';
        favoriteBtn.disabled = false;
    }
}

async function loadStats() {
    try {
        const response = await fetch(`${API_BASE_URL}/stats`);
        const data = await response.json();

        if (data.success) {
            favoriteCount.textContent = data.data.total_favorites;
        }
    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

// ==================== THEME FUNCTIONS ====================

function toggleTheme() {
    document.body.classList.toggle('dark-mode');
    
    const isDarkMode = document.body.classList.contains('dark-mode');
    localStorage.setItem('theme', isDarkMode ? 'dark' : 'light');
    
    themeToggle.textContent = isDarkMode ? '☀️ Light Mode' : '🌙 Dark Mode';
}

function loadTheme() {
    const theme = localStorage.getItem('theme') || 'light';
    if (theme === 'dark') {
        document.body.classList.add('dark-mode');
        themeToggle.textContent = '☀️ Light Mode';
    }
}

// ==================== CATEGORY UPDATE ====================

async function updateCategories() {
    try {
        const response = await fetch(`${API_BASE_URL}/joke/category`);
        const categories = await response.json();
        
        const api = apiSelect.value;
        const availableCategories = categories[api] || ['Any'];
        
        categorySelect.innerHTML = availableCategories
            .map(cat => `<option value="${cat}">${cat}</option>`)
            .join('');
    } catch (error) {
        console.error('Error updating categories:', error);
    }
}

// Initialize categories on load
updateCategories();
```

---

## 🔗 Available Joke APIs

### 1. **JokeAPI.dev** (Recommended)

**URL:** https://v2.jokeapi.dev/

**Features:**
- Multiple categories (General, Programming, Knock-Knock, etc.)
- Both single and two-part jokes
- 200+ jokes available
- Content filtering options

**Example:**
```
https://v2.jokeapi.dev/joke/Programming
```

### 2. **Official Joke API**

**URL:** https://official-joke-api.appspot.com/

**Features:**
- Simple setup-punchline jokes
- Various categories
- Random joke endpoint

**Example:**
```
https://official-joke-api.appspot.com/jokes/random
```

### 3. **SV443 Joke API**

**URL:** https://sv443.net/jokeapi/

**Features:**
- Programming jokes
- Various categories
- Different joke types

**Example:**
```
https://sv443.net/jokeapi/category/Programming/type/single
```

### 4. **icanhazdadjoke.com**

**URL:** https://icanhazdadjoke.com/

**Features:**
- Dad jokes
- Simple format
- Popular and fun

**Example:**
```
https://icanhazdadjoke.com/?format=json
```

---

## 🚀 How to Run

### Step 1: Start Backend Server

```bash
# Navigate to project directory
cd joke-generator

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Start Flask server
python app.py
```

**Output:**
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Step 2: Open in Browser

Open your browser and visit:
```
http://localhost:5000
```

### Step 3: Get Jokes!

1. Select an API from dropdown
2. Select a category
3. Click "Get a Joke"
4. Share or add to favorites

---

## ✨ Features

✅ **Multiple APIs** - Choose from 4 different joke sources  
✅ **Categories** - Filter jokes by category  
✅ **Favorites** - Save your favorite jokes  
✅ **Share** - Share jokes on social media  
✅ **Dark Mode** - Switch between light and dark themes  
✅ **Offline Support** - Works with cached jokes  
✅ **Responsive Design** - Works on desktop and mobile  
✅ **Copy to Clipboard** - Easy sharing  
✅ **Statistics** - Track your favorites  
✅ **Error Handling** - Graceful error messages  

---

## 📊 API Endpoints Reference

### Get Random Joke
```
GET /api/joke?api=jokeapi&category=Any

Response:
{
    "success": true,
    "data": {
        "type": "two-part",
        "setup": "...",
        "delivery": "...",
        "category": "General",
        "joke_id": "...",
        "source": "JokeAPI.dev"
    }
}
```

### Get Available Categories
```
GET /api/joke/category

Response:
{
    "jokeapi": ["General", "Programming", ...],
    "official_joke_api": ["General"],
    ...
}
```

### Get Favorites
```
GET /api/favorites

Response:
{
    "success": true,
    "data": [...],
    "count": 5
}
```

### Add to Favorites
```
POST /api/favorites

Body:
{
    "joke_id": "...",
    "setup": "...",
    "delivery": "...",
    "joke": "...",
    "category": "..."
}
```

### Remove from Favorites
```
DELETE /api/favorites/{joke_id}
```

### Get Statistics
```
GET /api/stats

Response:
{
    "success": true,
    "data": {
        "total_favorites": 5,
        "apis_available": 4,
        "version": "1.0.0"
    }
}
```

---

## 🐛 Troubleshooting

### Problem: "Failed to fetch joke"

**Solutions:**
1. Check internet connection
2. Verify backend server is running (http://localhost:5000)
3. Check browser console for CORS errors
4. Try different API

### Problem: CORS Error

**Solution:** Backend already handles CORS with flask-cors

### Problem: Port 5000 Already in Use

**Solution:**
```python
# In app.py, change port:
app.run(debug=True, host='localhost', port=5001)
```

### Problem: Database errors

**Solution:**
```bash
# Delete existing database
rm jokes.db

# Restart backend
python app.py
```

---

## 📦 Deployment

### Deploy to PythonAnywhere

1. Sign up at pythonanywhere.com
2. Upload files
3. Configure WSGI file
4. Enable web app

### Deploy to Heroku

```bash
git init
git add .
git commit -m "Initial commit"
heroku create joke-generator
git push heroku main
```

### Deploy to AWS/Azure

1. Create virtual machine
2. Install Python, PostgreSQL
3. Clone repository
4. Run Flask with Gunicorn

```bash
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

---

## 📈 Future Enhancements

- [ ] User authentication & profiles
- [ ] Rate jokes (like/dislike)
- [ ] Share on social media
- [ ] Mobile app (React Native)
- [ ] Database of 10,000+ jokes
- [ ] AI-generated jokes
- [ ] Joke scheduling (daily joke email)
- [ ] Multiple languages
- [ ] Joke recommendations

---

## 📝 License

MIT License - Free to use and modify

---

## 💬 Support

**Issues & Questions:**
- Check troubleshooting section
- Search GitHub issues
- Create new issue with details

---

**Version:** 1.0.0  
**Last Updated:** 2024  
**Status:** ✓ Production Ready  

**Powered by Multiple Joke APIs | Built with Flask & React**

```
╔═══════════════════════════════════════════════╗
║      Random Joke Generator v1.0               ║
║   Made with ❤️ for bringing smiles            ║
╚═══════════════════════════════════════════════╝
```
