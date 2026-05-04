from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required, current_user
from werkzeug.security import generate_password_hash
from extensions import db
from models import User

admin = Blueprint('admin', __name__)

@admin.route('/admin')
@login_required
def admin_dashboard():
    if current_user.rolle != 'admin':
        return redirect(url_for('index'))
    users = User.query.all()
    return render_template('admin.html', users=users)

@admin.route('/admin/user/neu', methods=['GET', 'POST'])
@login_required
def neuer_user():
    if current_user.rolle != 'admin':
        return redirect(url_for('index'))
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        rolle = request.form.get('rolle')
        neuer = User(
            username=username,
            password=generate_password_hash(password),
            rolle=rolle
        )
        db.session.add(neuer)
        db.session.commit()
        return redirect(url_for('admin.admin_dashboard'))
    return render_template('neuer_user.html')

@admin.route('/admin/user/loeschen/<int:user_id>')
@login_required
def user_loeschen(user_id):
    if current_user.rolle != 'admin':
        return redirect(url_for('index'))
    user = User.query.get(user_id)
    if user:
        db.session.delete(user)
        db.session.commit()
    return redirect(url_for('admin.admin_dashboard'))