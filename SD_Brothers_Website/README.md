# SD Brothers Dairy - Website (Flask)
A simple Flask website for **SD Brothers (Sons and Dad)** dairy farm.

## Features
- Home page showing today's milk rate
- About, Products, Gallery, Contact pages
- Simple admin dashboard to update milk rate and announcements
- SQLite database
- Templates using Jinja2
- Static assets (CSS/JS/images)

## Quick start (local)
1. Create a virtualenv:
   ```
   python -m venv venv
   source venv/bin/activate   # macOS/Linux
   venv\Scripts\activate    # Windows
   ```
2. Install requirements:
   ```
   pip install -r requirements.txt
   ```
3. Initialize database:
   ```
   python init_db.py
   ```
4. Run the app:
   ```
   flask run
   ```
   or
   ```
   python app.py
   ```

Admin credentials (default for local testing):
- username: admin
- password: adminpass

Change password after first login in production.

