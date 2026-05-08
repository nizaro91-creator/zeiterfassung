from flask import Flask, render_template
from flask_login import login_required, current_user
from extensions import db, login_manager
from models import User, Zeiteintrag

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mein-geheimer-schluessel'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///zeiterfassung.db'

db.init_app(app)
login_manager.init_app(app)
login_manager.login_view = 'auth.login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

from auth import auth
app.register_blueprint(auth)

from admin import admin
app.register_blueprint(admin)

from tracking import tracking
app.register_blueprint(tracking)

@app.route('/')
@login_required
def index():
    aktiver_eintrag = Zeiteintrag.query.filter_by(
        user_id=current_user.id,
        end_zeit=None
    ).first()
    eintraege = Zeiteintrag.query.filter_by(
        user_id=current_user.id
    ).order_by(Zeiteintrag.start_zeit.desc()).limit(10).all()
    return render_template('index.html',
                           aktiver_eintrag=aktiver_eintrag,
                           eintraege=eintraege)

if __name__ == '__main__':
    app.run(debug=True)