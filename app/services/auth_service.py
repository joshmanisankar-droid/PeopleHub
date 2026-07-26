import bcrypt
from flask import jsonify
from app.extensions import db
from app.models.user import User
from flask_jwt_extended import create_access_token
def register_user(username, email, password):
    if User.query.filter_by(username=username).first():
        return None, "Username already exists"
    if User.query.filter_by(email=email).first():
        return None, "Email already exists"
    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")
    user = User(
        username=username,
        email=email,
        password=hashed_password
    )
    db.session.add(user)
    db.session.commit()
    return user, None



def login_user(username, password):
    user = User.query.filter_by(username=username).first()
    if not user:
        return None, "Invalid username or password"
    if not bcrypt.checkpw(
        password.encode("utf-8"),
        user.password.encode("utf-8")
    ):
        return None, "Invalid username or password"
    access_token = create_access_token(identity=str(user.id))
    return access_token, None

def get_current_user(user_id):
    return User.query.get(user_id)