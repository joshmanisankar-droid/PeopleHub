import os 
BASE_DIR=os.path.abspath(os.path.dirname(__file__))


DATABASE_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "instance"))
os.makedirs(DATABASE_DIR, exist_ok=True)

class Config:
    SECRET_KEY="peoplehub-secret-key"
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(DATABASE_DIR, 'peoplehub.db')}"
    SQLALCHEMY_TRACK_MODIFICATIONS=False
    JWT_SECRET_KEY = "change-this-to-a-long-random-secret"

