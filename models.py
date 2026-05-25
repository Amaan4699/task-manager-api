from db import db
class User(db.Model):
    tasks=db.relationship("Task",backref="user",lazy=True)
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(100),unique=True,nullable=False)
    password=db.Column(db.String(200),nullable=False)
    age=db.Column(db.Integer)
class Task(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(50),nullable=False)
    completed=db.Column(db.Boolean,default=False)
    user_id=db.Column(db.Integer,db.ForeignKey("user.id"),nullable=False)

