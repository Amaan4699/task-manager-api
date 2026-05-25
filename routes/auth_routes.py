from flask import Blueprint,request,jsonify
from db import db
from flask import current_app
import bcrypt
import uuid
import jwt
import datetime
from models import User
#from app import db


auth_bp=Blueprint("auth",__name__)
#tokens={}




@auth_bp.route("/signup",methods=["POST"])
def signup():
    request_data=request.json
    required_fields=["name","password","age"]
    for field in required_fields:
            if field not in request_data:
                return jsonify({"error":f"{field} is required"}),400
   
    #hash password
    hashed_password=bcrypt.hashpw(
        request_data["password"].encode("utf-8"),
        bcrypt.gensalt()
    )


    existing_user=User.query.filter_by(
         username=request_data["name"]
    ).first()
    if existing_user:
        return jsonify({"error":"user already exists"}),400
    new_user=User(
         username=request_data["name"],
         password=hashed_password,
         age=request_data.get("age")
    )
    db.session.add(new_user)
    db.session.commit()
    return jsonify({"message":"user created"}),201


@auth_bp.route("/login",methods=["POST"])
def login():
    request_data=request.json
    if not request_data or "name" not in request_data or "password" not in request_data:
        return jsonify({"error":"INVALID INPUT"}),400
    user=User.query.filter_by(
         username=request_data["name"]
    ).first()
    if not user:
        return jsonify({"error":"User not Found"}),404
    stored_password=user.password
    if bcrypt.checkpw(request_data["password"].encode("utf-8"),stored_password):
        token=jwt.encode(
             {
                  "username":user.username,
                  "exp":datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=1)
             },
             current_app.config["SECRET_KEY"],
             algorithm="HS256"
        )
        return jsonify({"message":"login successful",
                        "token":token})
    else:
        return jsonify({"error":"Invalid credentials"}),401



