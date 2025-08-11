# modules/booking.py
from flask import Blueprint, render_template, redirect, url_for, request, session, flash
from datetime import datetime
from extensions import mysql

bp = Blueprint('booking', __name__)

@bp.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM rooms WHERE is_available = 1")
    rooms = cur.fetchall()
    cur.close()

    # Convert room tuples to dicts and inject `status` field
    room_list = []
    for room in rooms:
        room_dict = {
            'id': room[0],
            'room_number': room[1],
            'room_type': room[2],
            'price': float(room[3]),
            'is_available': room[4],
            'description': room[5],
            'created_at': room[6],
            'status': 'Available' if room[4] == 1 else 'Unavailable'
        }
        room_list.append(room_dict)

    return render_template('dashboard.html', rooms=room_list)



@bp.route('/book/<int:room_id>', methods=['GET', 'POST'])
def book_room(room_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    
    if request.method == 'POST':
        check_in = request.form['check_in']
        check_out = request.form['check_out']
        user_id = session['user_id']

        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO bookings (user_id, room_id, check_in, check_out, status) VALUES (%s, %s, %s, %s, %s)",
                    (user_id, room_id, check_in, check_out, 'Pending'))
        cur.execute("UPDATE rooms SET is_available = 0 WHERE id = %s", (room_id,))
        mysql.connection.commit()
        cur.close()

        flash('Room booked successfully!', 'success')
        return redirect(url_for('booking.my_bookings'))
    
    return render_template('user/book_room.html', room_id=room_id)

@bp.route('/book', methods=['POST'])
def book_room_post():
    room_id = request.form.get('room_id')
    check_in = request.form.get('check_in')
    check_out = request.form.get('check_out')
    guests = request.form.get('guests')
    special_requests = request.form.get('special_requests')
    user_id = session.get('user_id')

    if not all([room_id, check_in, check_out, user_id]):
        flash("Missing information.")
        return redirect(request.referrer)

    # ✅ Use mysql.connection instead of get_db()
    cur = mysql.connection.cursor()
    cur.execute("""
        INSERT INTO bookings (user_id, room_id, check_in, check_out, guests, special_requests, status)
        VALUES (%s, %s, %s, %s, %s, %s, 'pending')
    """, (user_id, room_id, check_in, check_out, guests, special_requests))
    mysql.connection.commit()  # ✅ Don't forget to commit
    cur.close()

    flash("Booking successful!")
    return redirect(url_for('user.my_bookings'))
  # or wherever you want

@bp.route('/my-bookings', endpoint='my_bookings')
def view_bookings():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    user_id = session['user_id']
    cur = mysql.connection.cursor()
    cur.execute("""SELECT b.id, r.room_number, b.check_in, b.check_out, b.status 
                   FROM bookings b 
                   JOIN rooms r ON b.room_id = r.id 
                   WHERE b.user_id = %s""", (user_id,))
    bookings = cur.fetchall()
    cur.close()

    return render_template('user/view_bookings.html', bookings=bookings)

@bp.route('/cancel/<int:booking_id>')
def cancel_booking(booking_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    cur = mysql.connection.cursor()
    # Find room id first
    cur.execute("SELECT room_id FROM bookings WHERE id = %s", (booking_id,))
    room_id = cur.fetchone()[0]

    # Cancel the booking and update room
    cur.execute("DELETE FROM bookings WHERE id = %s", (booking_id,))
    cur.execute("UPDATE rooms SET is_available = 1 WHERE id = %s", (room_id,))
    mysql.connection.commit()
    cur.close()

    flash('Booking cancelled successfully.', 'info')
    return redirect(url_for('booking.view_bookings'))
