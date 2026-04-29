from extensions import db
from flask_login import UserMixin

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    rolle = db.Column(db.String(20), default='mitarbeiter')

class Zeiteintrag(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    start_zeit = db.Column(db.DateTime, nullable=False)
    end_zeit = db.Column(db.DateTime, nullable=True)
    taetigkeit = db.Column(db.String(200), nullable=True)