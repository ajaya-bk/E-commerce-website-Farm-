from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
import os

BASE_DIR = os.path.dirname(__file__)
DB_PATH = os.path.join(BASE_DIR, 'database.db')

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'change_this_secret_for_prod')

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def get_current_rate():
    conn = get_db()
    cur = conn.cursor()
    cur.execute('SELECT rate FROM milk_rate ORDER BY id DESC LIMIT 1')
    row = cur.fetchone()
    conn.close()
    return row['rate'] if row else None

@app.route('/')
def index():
    rate = get_current_rate()
    conn = get_db()
    cur = conn.cursor()
    cur.execute('SELECT * FROM announcements ORDER BY created_at DESC LIMIT 5')
    announcements = cur.fetchall()
    conn.close()
    return render_template('index.html', rate=rate, announcements=announcements)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/products')
def products():
    return render_template('products.html')

@app.route('/gallery')
def gallery():
    return render_template('gallery.html')

@app.route('/contact', methods=['GET','POST'])
def contact():
    if request.method == 'POST':
        # store contact in DB (simple)
        name = request.form.get('name')
        phone = request.form.get('phone')
        message = request.form.get('message')
        conn = get_db()
        cur = conn.cursor()
        cur.execute('INSERT INTO contacts (name, phone, message) VALUES (?,?,?)', (name, phone, message))
        conn.commit()
        conn.close()
        flash('Thank you! We will contact you shortly.', 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html')

# Admin routes
@app.route('/admin', methods=['GET','POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM users WHERE username = ?', (username,))
        user = cur.fetchone()
        conn.close()
        if user and check_password_hash(user['password_hash'], password):
            session['admin'] = username
            return redirect(url_for('admin_dashboard'))
        flash('Invalid credentials', 'danger')
    return render_template('admin_login.html')

@app.route('/admin/dashboard')
def admin_dashboard():
    if 'admin' not in session:
        return redirect(url_for('admin_login'))
    rate = get_current_rate()
    conn = get_db()
    cur = conn.cursor()
    cur.execute('SELECT * FROM announcements ORDER BY created_at DESC LIMIT 5')
    ann = cur.fetchall()
    conn.close()
    return render_template('admin_dashboard.html', rate=rate, announcements=ann)

@app.route('/admin/update_rate', methods=['POST'])
def update_rate():
    if 'admin' not in session:
        return redirect(url_for('admin_login'))
    new_rate = request.form.get('rate')
    if not new_rate:
        flash('Rate is required', 'warning')
        return redirect(url_for('admin_dashboard'))
    conn = get_db()
    cur = conn.cursor()
    cur.execute('INSERT INTO milk_rate (rate) VALUES (?)', (new_rate,))
    conn.commit()
    conn.close()
    flash('Milk rate updated', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/add_announcement', methods=['POST'])
def add_announcement():
    if 'admin' not in session:
        return redirect(url_for('admin_login'))
    content = request.form.get('content')
    if content:
        conn = get_db()
        cur = conn.cursor()
        cur.execute('INSERT INTO announcements (content) VALUES (?)', (content,))
        conn.commit()
        conn.close()
        flash('Announcement added', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/logout')
def logout():
    session.pop('admin', None)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)