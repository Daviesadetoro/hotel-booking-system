from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from extensions import mysql

bp = Blueprint('user', __name__)

@bp.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        subject = request.form['subject']
        message = request.form['message']

        conn = mysql.connection
        cur = conn.cursor()
        cur.execute("INSERT INTO feedback (name, email, subject, message) VALUES (%s, %s, %s, %s)",
                    (name, email, subject, message))
        conn.commit()
        cur.close()

        flash('Your message has been sent successfully!', 'success')
        return redirect(url_for('user.contact'))

    return render_template('user/contact.html')

@bp.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    rooms = [
        {"id": 1, "room_type": "Deluxe", "price": 120, "image": "room1.jpg", "status": "Available"},
        # Add more rooms if needed
    ]

    if request.method == 'POST':
        room_id = int(request.form['room_id'])
        check_in = request.form['check_in']
        check_out = request.form['check_out']

        selected_room = next((r for r in rooms if r['id'] == room_id), None)
        if selected_room:
            return redirect(url_for('user.booking_success',
                                    room_id=selected_room['id'],
                                    check_in=check_in,
                                    check_out=check_out))
    
    return render_template('user/dashboard.html', rooms=rooms)


@bp.route('/book_room')
def book_room():
    return render_template('user/book_room.html')

@bp.route('/my_bookings')
def my_bookings():
    return render_template('user/view_bookings.html')

@bp.route('/profile', methods=['GET', 'POST'])
def profile():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    conn = mysql.connection
    cur = conn.cursor()

    if request.method == 'POST':
        name = request.form['name']
        phone = request.form['phone']
        cur.execute("UPDATE users SET name=%s, phone=%s WHERE id=%s", (name, phone, session['user_id']))
        conn.commit()

    cur.execute("SELECT * FROM users WHERE id = %s", (session['user_id'],))
    user_data = cur.fetchone()
    cur.close()

    user = {
        'id': user_data[0],
        'name': user_data[1],
        'email': user_data[2],
        'phone': user_data[4]
    }

    return render_template('user/profile.html', user=user)

# ✅ NEW ROUTE: Change Password (to fix the BuildError)
@bp.route('/change-password', methods=['POST'])
def change_password():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    current_password = request.form['current_password']
    new_password = request.form['new_password']
    confirm_password = request.form['confirm_password']

    conn = mysql.connection
    cur = conn.cursor()
    cur.execute("SELECT password FROM users WHERE id = %s", (session['user_id'],))
    stored_password = cur.fetchone()[0]

    # Optional: If you're using werkzeug.security to hash passwords
    from werkzeug.security import check_password_hash, generate_password_hash

    if not check_password_hash(stored_password, current_password):
        flash("Current password is incorrect.", "danger")
        return redirect(url_for('user.profile'))

    if new_password != confirm_password:
        flash("New passwords do not match.", "danger")
        return redirect(url_for('user.profile'))

    hashed_password = generate_password_hash(new_password)
    cur.execute("UPDATE users SET password = %s WHERE id = %s", (hashed_password, session['user_id']))
    conn.commit()
    cur.close()

    flash("Password updated successfully!", "success")
    return redirect(url_for('user.profile'))

@bp.route('/update-preferences', methods=['POST'])
def update_preferences():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    # Get form data
    email_notifications = 'email_notifications' in request.form
    sms_alerts = 'sms_alerts' in request.form

    # Update the user's preferences in the database
    user_id = session['user_id']
    cur = mysql.connection.cursor()
    cur.execute("""
        UPDATE users SET email_notifications = %s, sms_alerts = %s WHERE id = %s
    """, (email_notifications, sms_alerts, user_id))
    mysql.connection.commit()
    cur.close()

    flash('Preferences updated successfully.', 'success')
    return redirect(url_for('user.profile'))

@bp.route('/booking-success')
def booking_success():
    room_id = int(request.args.get('room_id'))
    check_in = request.args.get('check_in')
    check_out = request.args.get('check_out')

    rooms = [
        {"id": 1, "room_type": "Deluxe", "price": 120, "image": "room1.jpg", "status": "Available"},
        # same room list as above
    ]

    room = next((r for r in rooms if r['id'] == room_id), None)
    return render_template('user/booking_success.html',
                           room=room,
                           check_in=check_in,
                           check_out=check_out)

