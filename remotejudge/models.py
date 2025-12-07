from datetime import datetime
from remotejudge.app import db

from flask_login import UserMixin

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, index=True)
    password_hash = db.Column(db.String(128))
    email = db.Column(db.String(64), unique=True)
    is_admin = db.Column(db.Boolean, default=False)
    codeforces_handle = db.Column(db.String(64))
    spoj_handle = db.Column(db.String(64))
    uva_handle = db.Column(db.String(64))
    atcoder_handle = db.Column(db.String(64))
    submissions = db.relationship('Submission', backref='author', lazy='dynamic')

    def get_id(self):
        return str(self.id)

    def is_authenticated(self):
        return True

    def is_active(self):
        return True

    def is_anonymous(self):
        return False

class Problem(db.Model):
    __tablename__ = 'problems'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128))
    description = db.Column(db.Text)
    time_limit = db.Column(db.Integer)
    memory_limit = db.Column(db.Integer)
    source = db.Column(db.String(64), default='local')
    difficulty = db.Column(db.String(32))
    test_data_path = db.Column(db.String(256))
    submissions = db.relationship('Submission', backref='problem', lazy='dynamic')

class Submission(db.Model):
    __tablename__ = 'submissions'
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.Text)
    language = db.Column(db.String(32))
    result = db.Column(db.String(32))
    time_used = db.Column(db.Integer)
    memory_used = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    problem_id = db.Column(db.Integer, db.ForeignKey('problems.id'))
