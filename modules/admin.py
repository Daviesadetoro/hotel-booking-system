# modules/admin.py
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from extensions import mysql
from MySQLdb.cursors import DictCursor
import MySQLdb.cursors


bp = Blueprint('admin', __name__, url_prefix='/admin')

# Dummy admin check (replace with proper role-based auth if needed)
def is_admin():
    return session.get('user_role') == 'admin'


@bp.route('/admin')
def admin_dashboard():
    if not is_admin():
        flash('Unauthorized access', 'danger')
        return redirect(url_for('auth.login'))

    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM rooms")
    rooms = cur.fetchall()
    cur.execute("SELECT b.id, u.name, r.room_number, b.check_in, b.check_out, b.status FROM bookings b JOIN users u ON b.user_id = u.id JOIN rooms r ON b.room_id = r.id")
    bookings = cur.fetchall()
    cur.close()

    return render_template('admin/dashboard.html', rooms=rooms, bookings=bookings)

@bp.route('/admin/add-room', methods=['GET', 'POST'])
def add_room():
    if not is_admin():
        return redirect(url_for('auth.login'))

    if request.method == 'POST':
        room_number = request.form['room_number']
        room_type = request.form['room_type']
        price = request.form['price']

        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO rooms (room_number, room_type, price, status) VALUES (%s, %s, %s, 'available')",
                    (room_number, room_type, price))
        mysql.connection.commit()
        cur.close()

        flash('Room added successfully.', 'success')
        return redirect(url_for('admin.admin_dashboard'))

    return render_template('admin/add_room.html')

@bp.route('/admin/delete-room/<int:room_id>')
def delete_room(room_id):
    if not is_admin():
        return redirect(url_for('auth.login'))

    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM rooms WHERE id = %s", (room_id,))
    mysql.connection.commit()
    cur.close()

    flash('Room deleted.', 'info')
    return redirect(url_for('admin.admin_dashboard'))

@bp.route('/admin/approve/<int:booking_id>')
def approve_booking(booking_id):
    if not is_admin():
        return redirect(url_for('auth.login'))

    cur = mysql.connection.cursor()
    cur.execute("UPDATE bookings SET status = 'Approved' WHERE id = %s", (booking_id,))
    mysql.connection.commit()
    cur.close()

    flash('Booking approved.', 'success')
    return redirect(url_for('admin.manage_bookings'))

@bp.route('/admin/reject/<int:booking_id>')
def reject_booking(booking_id):
    if not is_admin():
        return redirect(url_for('auth.login'))

    cur = mysql.connection.cursor()
    # Set room back to available
    cur.execute("SELECT room_id FROM bookings WHERE id = %s", (booking_id,))
    room_id = cur.fetchone()[0]
    cur.execute("UPDATE rooms SET status = 'available' WHERE id = %s", (room_id,))
    cur.execute("UPDATE bookings SET status = 'Rejected' WHERE id = %s", (booking_id,))
    mysql.connection.commit()
    cur.close()

    flash('Booking rejected.', 'warning')
    return redirect(url_for('admin.admin_dashboard'))
@bp.route('/admin/view-rooms')
def view_rooms():
    if not is_admin():
        return redirect(url_for('auth.login'))

    cur = mysql.connection.cursor(DictCursor)
    cur.execute("SELECT * FROM rooms")
    rooms = cur.fetchall()
    cur.close()

    return render_template('admin/view_rooms.html', rooms=rooms)
@bp.route('/edit-room/<int:room_id>', methods=['GET', 'POST'])
def edit_room(room_id):
    if not is_admin():
        return redirect(url_for('auth.login'))

    cur = mysql.connection.cursor(DictCursor)

    if request.method == 'POST':
        room_number = request.form['room_number']
        room_type = request.form['room_type']
        price = request.form['price']
        status = request.form['status']

        cur.execute("""
            UPDATE rooms SET room_number = %s, room_type = %s, price = %s, status = %s 
            WHERE id = %s
        """, (room_number, room_type, price, status, room_id))
        mysql.connection.commit()
        cur.close()

        flash('Room updated successfully.', 'success')
        return redirect(url_for('admin.view_rooms'))

    # GET request: load existing room info
    cur.execute("SELECT * FROM rooms WHERE id = %s", (room_id,))
    room = cur.fetchone()
    cur.close()

    if not room:
        flash('Room not found.', 'danger')
        return redirect(url_for('admin.view_rooms'))

    return render_template('admin/edit_room.html', room=room)

@bp.route('/admin/manage-bookings')
def manage_bookings():
    if not is_admin():
        return redirect(url_for('auth.login'))
    
    cur = mysql.connection.cursor(MySQLdb.cursors.DictCursor)

    cur.execute("""
        SELECT b.*, r.room_number, r.room_type, u.name as user_name, u.email
        FROM bookings b
        JOIN rooms r ON b.room_id = r.id
        JOIN users u ON b.user_id = u.id
    """)
    
    bookings = cur.fetchall()
    cur.close()
    
    return render_template('admin/manage_bookings.html', bookings=bookings)


@bp.route('/admin/disapprove/<int:booking_id>')
def disapprove_booking(booking_id):
    if not is_admin():
        return redirect(url_for('auth.login'))

    cur = mysql.connection.cursor()
    cur.execute("UPDATE bookings SET status = 'Disapproved' WHERE id = %s", (booking_id,))
    mysql.connection.commit()
    cur.close()

    flash('Booking disapproved.', 'warning')
    return redirect(url_for('admin.manage_bookings'))
