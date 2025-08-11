# modules/auth.py
from flask import Blueprint, render_template, redirect, url_for, request, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import mysql

bp = Blueprint('auth', __name__)

@bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])

        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO users (name, email, password) VALUES (%s, %s, %s)", (name, email, password))
        mysql.connection.commit()
        cur.close()

        flash('Registered successfully. Please login.', 'success')
        return redirect(url_for('auth.login'))

    return render_template('auth/register.html')

# @bp.route('/login', methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         email = request.form['email']
#         password_input = request.form['password']

#         cur = mysql.connection.cursor()
#         cur.execute("SELECT * FROM users WHERE email = %s", (email,))
#         user = cur.fetchone()
#         cur.close()

#         if user and check_password_hash(user[3], password_input):
#             session['user_id'] = user[0]
#             session['user_name'] = user[1]
#             session['user_role'] = user[4]  # store role in session

#             # Redirect based on role
#             if user[4] == 'admin':
#                 return redirect(url_for('admin.dashboard'))
#             else:
#                 return redirect(url_for('user.dashboard'))
#         else:
#             flash('Invalid credentials', 'danger')

#     return render_template('auth/login.html')
@bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password_input = request.form['password']

        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cur.fetchone()
      

        cur.close()

        if user and check_password_hash(user[3], password_input):
            session['user_id'] = user[0]
            session['user_name'] = user[1]
            session['user_role'] = user[5]
            session['user_role'] = user[5]
            print("Session Data:", dict(session))  # 👈 Add this
  # e.g., 'admin' or 'user'

            flash('Login successful!', 'success')

            # Redirect based on role
            if user[5] == 'admin':
                return redirect(url_for('admin.admin_dashboard'))

            else:
                return redirect(url_for('user.dashboard'))
        else:
            flash('Invalid credentials', 'danger')

    return render_template('auth/login.html')
@bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))
