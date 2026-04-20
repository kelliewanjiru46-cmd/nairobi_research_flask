from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SECRET_KEY'] = "NCCG2026"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///nairobi.db'

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String(100), nullable = False, unique = True)
    email = db.Column(db.String(150), nullable = False, unique = True)
    password = db.Column(db.String(200), nullable = False)
    role = db.Column(db.String(50), nullable = False, default = 'viewer')

@app.route('/')
def index():
    return "Nairobi County Research & Policy System"

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug = True)