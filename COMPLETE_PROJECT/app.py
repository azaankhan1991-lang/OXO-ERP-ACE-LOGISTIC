"""
JOKE GENERATOR - Flask Backend
Complete Production-Ready Code
"""

from flask import Flask, jsonify, render_template, request
from flask_cors import CORS
import requests
import os
from dotenv import load_dotenv
import sqlite3
from datetime import datetime
import logging
from functools import wraps
import json

# ==================== CONFIGURATION ====================

load_dotenv()

app = Flask(__name__)
CORS(app)

app.config['DEBUG'] = True
app.config['JSON_SORT_KEYS'] = False
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

# Database configuration
DATABASE = 'jokes.db'
LOG_FILE = 'joke_generator.log'

# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# ==================== DATABASE INITIALIZATION ====================

def init_db():
    """Initialize SQLite database with tables"""
    try:
        conn = sqlite3.connect(DATABASE)
        c = conn.cursor()
        
        # Favorites table
        c.execute('''
            CREATE TABLE IF NOT EXISTS favorites (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                joke_id TEXT UNIQUE NOT NULL,
                setup TEXT,
                delivery TEXT,
                joke TEXT,
                category TEXT,
                source TEXT,
                joke_type TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # API logs table
        c.execute('''
            CREATE TABLE IF NOT EXISTS api_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                api_name TEXT NOT NULL,
                category TEXT,
                status_code INTEGER,
                response_time FLOAT,
                success BOOLEAN,
                error_message TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # User preferences table
        c.execute('''
            CREATE TABLE IF NOT EXISTS user_preferences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                preference_key TEXT UNIQUE NOT NULL,
                preference_value TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Database initialization error: {str(e)}")
        raise

# Initialize database
try:
    init_db()
except Exception as e:
    logger.error(f"Failed to initialize database: {str(e)}")

# ==================== EXTERNAL APIs CONFIGURATION ====================

JOKE_APIS = {
    'jokeapi': {
        'name': 'JokeAPI.dev',
        'url': 'https://v2.jokeapi.dev/joke/{category}',
        'timeout': 5,
        'categories': ['General', 'Programming', 'Knock-Knock', 'Science', 'Dark', 'Pun', 'Spooky', 'Christmas'],
        'supported_types': ['single', 'twopart'],
        'headers': {}
    },
    'official_joke_api': {
        'name': 'Official Joke API',
        'url': 'https://official-joke-api.appspot.com/jokes/random',
        'timeout': 5,
        'categories': ['General', 'Programming', 'Knock-Knock'],
        'supported_types': ['twopart'],
        'headers': {'Accept': 'application/json'}
    },
    'sv443_joke_api': {
        'name': 'SV443 Joke API',
        'url': 'https://sv443.net/jokeapi/category/{category}/type/single',
        'timeout': 5,
        'categories': ['Programming', 'General', 'Knock-Knock'],
        'supported_types': ['single'],
        'headers': {}
    },
    'icanhazdad_jokes': {
        'name': 'icanhazdadjoke.com',
        'url': 'https://icanhazdadjoke.com',
        'timeout': 5,
        'categories': ['Dad Jokes'],
        'supported_types': ['single'],
        'headers': {'Accept': 'application/json'}
    }
}

# ==================== DECORATORS ====================

def log_api_call(f):
    """Decorator to log API calls"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        start_time = datetime.now()
        try:
            result = f(*args, **kwargs)
            duration = (datetime.now() - start_time).total_seconds()
            logger.info(f"{f.__name__} completed in {duration}s")
            return result
        except Exception as e:
            logger.error(f"Error in {f.__name__}: {str(e)}")
            raise
    return decorated_function

def error_handler(f):
    """Decorator for error handling"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except Exception as e:
            logger.error(f"Error in {f.__name__}: {str(e)}")
            return jsonify({
                'success': False,
                'error': str(e)
            }), 500
    return decorated_function

# ==================== DATABASE HELPER FUNCTIONS ====================

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def log_api_call_to_db(api_name, category, status_code, response_time, success, error_msg=None):
    """Log API call to database"""
    try:
        conn = get_db()
        c = conn.cursor()
        c.execute('''
            INSERT INTO api_logs (api_name, category, status_code, response_time, success, error_message)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (api_name, category, status_code, response_time, success, error_msg))
        conn.commit()
        conn.close()
    except Exception as e:
        logger.error(f"Error logging API call: {str(e)}")

# ==================== ROUTES ====================

@app.route('/')
def index():
    """Render main page"""
    try:
        return render_template('index.html')
    except Exception as e:
        logger.error(f"Error rendering index: {str(e)}")
        return "Error loading page", 500

@app.route('/api/joke', methods=['GET'])
@log_api_call
@error_handler
def get_joke():
    """
    Get random joke from external API
    
    Query Parameters:
    - api: 'jokeapi', 'official_joke_api', 'sv443_joke_api', 'icanhazdad_jokes'
    - category: Category name (depends on API)
    
    Returns:
        JSON with joke data
    """
    api_name = request.args.get('api', 'jokeapi')
    category = request.args.get('category', 'Any')
    
    if api_name not in JOKE_APIS:
        return jsonify({
            'success': False,
            'error': f'Unknown API: {api_name}'
        }), 400
    
    try:
        start_time = datetime.now()
        
        # Route to appropriate handler
        if api_name == 'jokeapi':
            joke_data = get_jokeapi_joke(category)
        elif api_name == 'official_joke_api':
            joke_data = get_official_joke_api_joke()
        elif api_name == 'sv443_joke_api':
            joke_data = get_sv443_joke_api_joke(category)
        elif api_name == 'icanhazdad_jokes':
            joke_data = get_icanhazdad_joke()
        
        response_time = (datetime.now() - start_time).total_seconds()
        log_api_call_to_db(api_name, category, 200, response_time, True)
        
        return jsonify({
            'success': True,
            'data': joke_data,
            'api_used': api_name,
            'timestamp': datetime.now().isoformat()
        }), 200
    
    except Exception as e:
        response_time = (datetime.now() - start_time).total_seconds()
        log_api_call_to_db(api_name, category, 500, response_time, False, str(e))
        
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/joke/category', methods=['GET'])
@log_api_call
@error_handler
def get_available_categories():
    """Get available joke categories for each API"""
    categories = {}
    for api_key, api_config in JOKE_APIS.items():
        categories[api_key] = api_config['categories']
    
    return jsonify({
        'success': True,
        'data': categories
    }), 200

@app.route('/api/favorites', methods=['GET'])
@log_api_call
@error_handler
def get_favorites():
    """Get all favorite jokes from database"""
    try:
        conn = get_db()
        c = conn.cursor()
        c.execute('SELECT * FROM favorites ORDER BY created_at DESC')
        favorites = [dict(row) for row in c.fetchall()]
        conn.close()
        
        return jsonify({
            'success': True,
            'data': favorites,
            'count': len(favorites)
        }), 200
    except Exception as e:
        logger.error(f"Error fetching favorites: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/favorites', methods=['POST'])
@log_api_call
@error_handler
def add_favorite():
    """Add joke to favorites"""
    try:
        data = request.json
        joke_id = data.get('joke_id', str(datetime.now().timestamp()))
        setup = data.get('setup', '')
        delivery = data.get('delivery', '')
        joke = data.get('joke', '')
        category = data.get('category', 'General')
        source = data.get('source', 'Unknown')
        joke_type = data.get('type', 'single')
        
        conn = get_db()
        c = conn.cursor()
        c.execute('''
            INSERT OR IGNORE INTO favorites 
            (joke_id, setup, delivery, joke, category, source, joke_type) 
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (joke_id, setup, delivery, joke, category, source, joke_type))
        conn.commit()
        conn.close()
        
        logger.info(f"Joke added to favorites: {joke_id}")
        
        return jsonify({
            'success': True,
            'message': 'Joke added to favorites'
        }), 201
    except Exception as e:
        logger.error(f"Error adding to favorites: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/favorites/<joke_id>', methods=['DELETE'])
@log_api_call
@error_handler
def remove_favorite(joke_id):
    """Remove joke from favorites"""
    try:
        conn = get_db()
        c = conn.cursor()
        c.execute('DELETE FROM favorites WHERE joke_id = ?', (joke_id,))
        conn.commit()
        conn.close()
        
        logger.info(f"Joke removed from favorites: {joke_id}")
        
        return jsonify({
            'success': True,
            'message': 'Joke removed from favorites'
        }), 200
    except Exception as e:
        logger.error(f"Error removing favorite: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/favorites/<joke_id>', methods=['GET'])
@log_api_call
@error_handler
def get_favorite(joke_id):
    """Get specific favorite joke"""
    try:
        conn = get_db()
        c = conn.cursor()
        c.execute('SELECT * FROM favorites WHERE joke_id = ?', (joke_id,))
        favorite = c.fetchone()
        conn.close()
        
        if favorite:
            return jsonify({
                'success': True,
                'data': dict(favorite)
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Favorite not found'
            }), 404
    except Exception as e:
        logger.error(f"Error fetching favorite: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/stats', methods=['GET'])
@log_api_call
@error_handler
def get_stats():
    """Get application statistics"""
    try:
        conn = get_db()
        c = conn.cursor()
        
        # Get favorite count
        c.execute('SELECT COUNT(*) FROM favorites')
        favorite_count = c.fetchone()[0]
        
        # Get API logs stats
        c.execute('SELECT COUNT(*) FROM api_logs WHERE success = 1')
        successful_calls = c.fetchone()[0]
        
        c.execute('SELECT COUNT(*) FROM api_logs WHERE success = 0')
        failed_calls = c.fetchone()[0]
        
        conn.close()
        
        return jsonify({
            'success': True,
            'data': {
                'total_favorites': favorite_count,
                'total_successful_api_calls': successful_calls,
                'total_failed_api_calls': failed_calls,
                'apis_available': len(JOKE_APIS),
                'version': '1.0.0'
            }
        }), 200
    except Exception as e:
        logger.error(f"Error getting stats: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/stats/api-usage', methods=['GET'])
@log_api_call
@error_handler
def get_api_usage_stats():
    """Get API usage statistics"""
    try:
        conn = get_db()
        c = conn.cursor()
        c.execute('''
            SELECT api_name, COUNT(*) as count, 
            SUM(CASE WHEN success = 1 THEN 1 ELSE 0 END) as successful,
            AVG(response_time) as avg_response_time
            FROM api_logs
            GROUP BY api_name
        ''')
        stats = [dict(row) for row in c.fetchall()]
        conn.close()
        
        return jsonify({
            'success': True,
            'data': stats
        }), 200
    except Exception as e:
        logger.error(f"Error getting API usage stats: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/preferences', methods=['GET'])
@log_api_call
@error_handler
def get_preferences():
    """Get user preferences"""
    try:
        conn = get_db()
        c = conn.cursor()
        c.execute('SELECT * FROM user_preferences')
        prefs = {row['preference_key']: row['preference_value'] for row in c.fetchall()}
        conn.close()
        
        return jsonify({
            'success': True,
            'data': prefs
        }), 200
    except Exception as e:
        logger.error(f"Error getting preferences: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/preferences', methods=['POST'])
@log_api_call
@error_handler
def set_preference():
    """Set user preference"""
    try:
        data = request.json
        key = data.get('key')
        value = data.get('value')
        
        if not key:
            return jsonify({
                'success': False,
                'error': 'Preference key is required'
            }), 400
        
        conn = get_db()
        c = conn.cursor()
        c.execute('''
            INSERT OR REPLACE INTO user_preferences (preference_key, preference_value, updated_at)
            VALUES (?, ?, CURRENT_TIMESTAMP)
        ''', (key, value))
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': 'Preference saved'
        }), 201
    except Exception as e:
        logger.error(f"Error setting preference: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat()
    }), 200

# ==================== JOKE API HANDLERS ====================

def get_jokeapi_joke(category='Any'):
    """
    Fetch joke from JokeAPI.dev
    
    API: https://v2.jokeapi.dev/
    Categories: General, Programming, Knock-Knock, etc.
    """
    try:
        url = f'https://v2.jokeapi.dev/joke/{category}'
        params = {
            'blacklistFlags': 'nsfw,religious,political,racist,sexist,explicit'
        }
        
        response = requests.get(url, params=params, timeout=5)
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
    except Exception as e:
        logger.error(f"Error fetching from JokeAPI: {str(e)}")
        raise

def get_official_joke_api_joke():
    """
    Fetch joke from Official Joke API
    
    API: https://official-joke-api.appspot.com/
    """
    try:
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
    except Exception as e:
        logger.error(f"Error fetching from Official Joke API: {str(e)}")
        raise

def get_sv443_joke_api_joke(category='Programming'):
    """
    Fetch joke from SV443 Joke API
    
    API: https://sv443.net/jokeapi/
    """
    try:
        url = f'https://sv443.net/jokeapi/category/{category}/type/single'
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
            'category': category,
            'joke_id': joke_id,
            'source': 'SV443 Joke API'
        }
    except Exception as e:
        logger.error(f"Error fetching from SV443 API: {str(e)}")
        raise

def get_icanhazdad_joke():
    """
    Fetch dad joke from icanhazdadjoke.com
    
    API: https://icanhazdadjoke.com/
    """
    try:
        url = 'https://icanhazdadjoke.com/'
        params = {'format': 'json'}
        response = requests.get(url, params=params, timeout=5)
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
    except Exception as e:
        logger.error(f"Error fetching from icanhazdadjoke: {str(e)}")
        raise

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    """404 error handler"""
    logger.error(f"404 Error: {str(error)}")
    return jsonify({
        'success': False,
        'error': 'Resource not found'
    }), 404

@app.errorhandler(500)
def server_error(error):
    """500 error handler"""
    logger.error(f"500 Error: {str(error)}")
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500

@app.errorhandler(400)
def bad_request(error):
    """400 error handler"""
    logger.error(f"400 Error: {str(error)}")
    return jsonify({
        'success': False,
        'error': 'Bad request'
    }), 400

# ==================== MAIN ====================

if __name__ == '__main__':
    logger.info("Starting Joke Generator Flask App")
    app.run(debug=True, host='0.0.0.0', port=5000)
