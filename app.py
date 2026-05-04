from flask import Flask, render_template
from extensions import db, login_manager
from models import User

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

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)