from flask import Flask
from routes.task_routes import task_bp
from routes.auth_routes import auth_bp
#from flask_sqlalchemy import SQLAlchemy
from models import User,Task
from db import db
from dotenv import load_dotenv
import os


app=Flask(__name__)
app.register_blueprint(task_bp)
app.register_blueprint(auth_bp)
load_dotenv()
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///database.db"
app.config["SECRET_KEY"]=os.getenv("SECRET_KEY")
db.init_app(app)
with app.app_context():
    db.create_all()


app.run(debug=True)

