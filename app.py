from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_cors import CORS
import os
from functools import wraps
from dotenv import load_dotenv

from database import get_db_connection, hash_password, ensure_database

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'bloodbridge_secret_key_2024')
CORS(app)

ensure_database()

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Routes - Public Pages
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        
        conn = get_db_connection()
        if not conn:
            return jsonify({'success': False, 'message': 'Database error'}), 500
        
        try:
            with conn.cursor() as cursor:
                cursor.execute('SELECT * FROM users WHERE email = %s', (email,))
                user = cursor.fetchone()
                
                if user and user['password'] == hash_password(password):
                    session['user_id'] = user['id']
                    session['user_email'] = user['email']
                    session['user_type'] = user['user_type']
                    return jsonify({'success': True, 'redirect': '/dashboard'})
                else:
                    return jsonify({'success': False, 'message': 'Invalid email or password'})
        finally:
            conn.close()
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        data = request.get_json()
        
        conn = get_db_connection()
        if not conn:
            return jsonify({'success': False, 'message': 'Database error'}), 500
        
        try:
            with conn.cursor() as cursor:
                # Check if email exists
                cursor.execute('SELECT id FROM users WHERE email = %s', (data.get('email'),))
                if cursor.fetchone():
                    return jsonify({'success': False, 'message': 'Email already registered'})
                
                # Insert new user
                cursor.execute('''
                    INSERT INTO users (full_name, email, phone, password, blood_group, gender, 
                    date_of_birth, division, district, upazila, address, user_type)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ''', (
                    data.get('full_name'),
                    data.get('email'),
                    data.get('phone'),
                    hash_password(data.get('password')),
                    data.get('blood_group'),
                    data.get('gender'),
                    data.get('date_of_birth'),
                    data.get('division'),
                    data.get('district'),
                    data.get('upazila'),
                    data.get('address'),
                    'donor'
                ))
                conn.commit()
                
                return jsonify({'success': True, 'message': 'Registration successful! Please login.'})
        finally:
            conn.close()
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

# Dashboard Routes
@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@app.route('/profile')
@login_required
def profile():
    return render_template('profile.html')

@app.route('/search-donor')
def search_donor():
    return render_template('search-donor.html')

@app.route('/emergency-request')
def emergency_request():
    return render_template('emergency-request.html')

@app.route('/hospitals')
def hospitals():
    return render_template('hospitals.html')

@app.route('/blood-banks')
def blood_banks():
    return render_template('blood-banks.html')

@app.route('/donation-history')
@login_required
def donation_history():
    return render_template('donation-history.html')

@app.route('/notifications')
@login_required
def notifications():
    return render_template('notifications.html')

@app.route('/leaderboard')
def leaderboard():
    return render_template('leaderboard.html')

# API Routes
@app.route('/api/user', methods=['GET'])
def get_user():
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Not authenticated'}), 401
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'success': False, 'message': 'Database error'}), 500
    
    try:
        with conn.cursor() as cursor:
            cursor.execute('SELECT * FROM users WHERE id = %s', (session['user_id'],))
            user = cursor.fetchone()
            if user:
                user.pop('password', None)
                user['date_of_birth'] = str(user['date_of_birth'])
                user['created_at'] = str(user['created_at'])
                return jsonify({'success': True, 'user': user})
            return jsonify({'success': False, 'message': 'User not found'})
    finally:
        conn.close()

@app.route('/api/donors', methods=['GET'])
def get_donors():
    blood_group = request.args.get('blood_group')
    division = request.args.get('division')
    district = request.args.get('district')
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'success': False, 'message': 'Database error'}), 500
    
    try:
        query = "SELECT id, full_name, blood_group, district, upazila, phone, last_donation FROM users WHERE user_type = 'donor' AND availability = 1"
        params = []
        
        if blood_group:
            query += ' AND blood_group = %s'
            params.append(blood_group)
        if division:
            query += ' AND division = %s'
            params.append(division)
        if district:
            query += ' AND district = %s'
            params.append(district)
        
        query += ' LIMIT 50'
        
        with conn.cursor() as cursor:
            cursor.execute(query, params)
            donors = cursor.fetchall()
            return jsonify({'success': True, 'donors': donors})
    finally:
        conn.close()

@app.route('/api/emergency-requests', methods=['GET', 'POST'])
def emergency_requests():
    if request.method == 'GET':
        conn = get_db_connection()
        if not conn:
            return jsonify({'success': False, 'message': 'Database error'}), 500
        
        try:
            with conn.cursor() as cursor:
                cursor.execute('''
                    SELECT * FROM emergency_requests 
                    WHERE status = 'active'
                    ORDER BY created_at DESC 
                    LIMIT 20
                ''')
                requests_list = cursor.fetchall()
                for req in requests_list:
                    req['created_at'] = str(req['created_at'])
                return jsonify({'success': True, 'requests': requests_list})
        finally:
            conn.close()
    
    else:  # POST
        if 'user_id' not in session:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        data = request.get_json()
        conn = get_db_connection()
        if not conn:
            return jsonify({'success': False, 'message': 'Database error'}), 500
        
        try:
            with conn.cursor() as cursor:
                cursor.execute('''
                    INSERT INTO emergency_requests 
                    (user_id, patient_name, blood_group, hospital, division, district, upazila, 
                     required_date, units_required, emergency_level, phone, description, status)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 'active')
                ''', (
                    session['user_id'],
                    data.get('patient_name'),
                    data.get('blood_group'),
                    data.get('hospital'),
                    data.get('division'),
                    data.get('district'),
                    data.get('upazila'),
                    data.get('required_date'),
                    data.get('units_required'),
                    data.get('emergency_level'),
                    data.get('phone'),
                    data.get('description')
                ))
                conn.commit()
                return jsonify({'success': True, 'message': 'Emergency request created'})
        finally:
            conn.close()

@app.route('/api/hospitals', methods=['GET'])
def get_hospitals():
    conn = get_db_connection()
    if not conn:
        return jsonify({'success': False, 'message': 'Database error'}), 500
    
    try:
        with conn.cursor() as cursor:
            cursor.execute('SELECT * FROM hospitals LIMIT 50')
            hospitals_list = cursor.fetchall()
            return jsonify({'success': True, 'hospitals': hospitals_list})
    finally:
        conn.close()

@app.route('/api/blood-stock', methods=['GET'])
def get_blood_stock():
    conn = get_db_connection()
    if not conn:
        return jsonify({'success': False, 'message': 'Database error'}), 500
    
    try:
        with conn.cursor() as cursor:
            cursor.execute('SELECT * FROM blood_stock ORDER BY updated_at DESC LIMIT 100')
            stock = cursor.fetchall()
            for item in stock:
                item['updated_at'] = str(item['updated_at'])
            return jsonify({'success': True, 'stock': stock})
    finally:
        conn.close()

@app.route('/api/leaderboard', methods=['GET'])
def get_leaderboard():
    conn = get_db_connection()
    if not conn:
        return jsonify({'success': False, 'message': 'Database error'}), 500
    
    try:
        with conn.cursor() as cursor:
            cursor.execute('''
                SELECT id, full_name, blood_group, total_donations, lives_saved 
                FROM users 
                WHERE user_type = 'donor'
                ORDER BY total_donations DESC 
                LIMIT 100
            ''')
            leaders = cursor.fetchall()
            return jsonify({'success': True, 'leaders': leaders})
    finally:
        conn.close()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
