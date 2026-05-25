from flask import Blueprint,request,jsonify
from db import db
import bcrypt
import uuid
import jwt
from flask import current_app
from models import Task,User
from db import db


task_bp=Blueprint("task",__name__)




@task_bp.route("/tasks",methods=["POST"])
def create_task():
    request_data=request.json
    if "title" not in request_data:
        return jsonify({"error":"Title Required"}),400
    if not request_data:
        return jsonify({"error":"Request Body missing"}),400
    if request_data["title"].strip()=="":
        return jsonify({"error":"Title cannot be empty"}),400
    token=request.headers.get("Authorization")
    if not token:
        return jsonify({"error":"unauthorized"}),401
    try:
        token_data=jwt.decode(
            token,
            current_app.config["SECRET_KEY"],
            algorithms=["HS256"]    
        )
        current_user=token_data["username"]
    except jwt.ExpiredSignatureError:
        return jsonify({"error":"Token expired"}),401
    except jwt.InvalidTokenError:
        return jsonify({"error":"Invalid token"}),401
    user=User.query.filter_by(
        username=current_user
    ).first()
    new_task=Task(
        title=request_data["title"],
        user_id=user.id
    )
    db.session.add(new_task)
    db.session.commit()
    return jsonify({"message":"Task Successfully Added"},
                   {"task":{"Title":request_data["title"],
                           "complete":0,
                           "owner":current_user}}),201


@task_bp.route("/tasks",methods=["GET"])
def get_task():
    token=request.headers.get("Authorization")
    if not token:
        return jsonify({"error":"unauthorized"}),401
    try:
        token_data=jwt.decode(
            token,
            current_app.config["SECRET_KEY"],
            algorithms=["HS256"]    
        )
        current_user=token_data["username"]
    except jwt.ExpiredSignatureError:
        return jsonify({"error":"Token expired"}),401
    except jwt.InvalidTokenError:
        return jsonify({"error":"Invalid token"}),401
    user=User.query.filter_by(
    username=current_user
    ).first()
    page=request.args.get("page",1,type=int)
    limit=request.args.get("limit",5,type=int)
    completed=request.args.get("completed")
    offset=(page-1)*limit
    search=request.args.get("search")
    query=Task.query.filter_by(
        user_id=user.id)
    if search:
        query=query.filter(
        Task.title.contains(search))
    if completed=="true":
        query=query.filter_by(completed=True)
    elif completed=="false":
        query=query.filter_by(completed=False)
    tasks=query.offset(offset).limit(limit).all()
    task_list=[]
    for task in tasks:
        task_list.append({
            "id":task.id,
            "title":task.title,
            "completed":task.completed,
            "user id":task.user_id
        })
    return jsonify(task_list),200


@task_bp.route("/tasks/<int:id>",methods=["PUT"])
def update_task(id):
    token=request.headers.get("Authorization")
    if not token:
        return jsonify({"error":"unauthorized"}),401
    try:
        token_data=jwt.decode(
            token,
            current_app.config["SECRET_KEY"],
            algorithms=["HS256"]    
        )
        current_user=token_data["username"]
    except jwt.ExpiredSignatureError:
        return jsonify({"error":"Token expired"}),401
    except jwt.InvalidTokenError:
        return jsonify({"error":"Invalid token"}),401
    user=User.query.filter_by(
    username=current_user
    ).first()
    task=Task.query.filter_by(
        user_id=user.id,
        id=id
    ).first()
    if not task:
        return jsonify({"error":"Task not Found"}),404
    task.completed=True
    db.session.commit()
    return jsonify({"message":"Task Updated"})


@task_bp.route("/tasks/<int:id>",methods=["DELETE"])
def delete_task(id):
    token=request.headers.get("Authorization")
    if not token:
        return jsonify({"error":"unauthorized"}),401
    try:
        token_data=jwt.decode(
            token,
            current_app.config["SECRET_KEY"],
            algorithms=["HS256"]    
        )
        current_user=token_data["username"]
    except jwt.ExpiredSignatureError:
        return jsonify({"error":"Token expired"}),401
    except jwt.InvalidTokenError:
        return jsonify({"error":"Invalid token"}),401
    user=User.query.filter_by(
    username=current_user
    ).first()
    task=Task.query.filter_by(
        user_id=user.id,
        id=id
    ).first()
    #task = Task.query.get(id)
    #current_user=tokens[token]
    if not task:
        return jsonify({"error":"Task not Found"}),404
    db.session.delete(task)
    db.session.commit()
    return jsonify({"message":"Task Deleted Succesfully"}),200



