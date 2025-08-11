# app.py

from flask import Flask, render_template
from config import Config
from MySQLdb.cursors import DictCursor
from extensions import mysql 
from modules import auth, user, admin
from modules.booking import bp as booking_bp # ✅ import from extensions

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Initialize MySQL with app
mysql.init_app(app)

# Import and register Blueprints
from modules import auth, user, admin
app.register_blueprint(auth.bp)
app.register_blueprint(user.bp)
app.register_blueprint(admin.bp)
app.register_blueprint(booking_bp)

# Homepage Route
@app.route('/')
def index():
    cur = mysql.connection.cursor(DictCursor)

    cur.execute("SELECT * FROM rooms WHERE is_available = 1 LIMIT 3")

    rooms = cur.fetchall()
    cur.close()
    return render_template('index.html', rooms=rooms)

if __name__ == "__main__":
    app.run(debug=True)
