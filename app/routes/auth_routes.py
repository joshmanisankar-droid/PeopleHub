from flask import Blueprint,request,jsonify
from app.models.user import User

from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity
)

from app.services.auth_service import (
    register_user,
    login_user,
    get_current_user
)
auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/api/v1/auth"
)

@auth_bp.route("/register",methods=["POST"])
def register():
    data=request.get_json()
    if not data:
        return jsonify({
            "success": False,
            "message": "Request body is required"
        }), 400
    required_fields = ["username", "email", "password"]
    for field in required_fields:
        if field not in data or not data[field]:
            return jsonify({
                "success": False,
                "message": f"{field} is required"
            }), 400
    user, error = register_user(
        username=data["username"],
        email=data["email"],
        password=data["password"]
    )
    if error:
        return jsonify({
            "success": False,
            "message": error
        }), 400
    return jsonify({
        "success": True,
        "message": "User registered successfully",

        "data": user.to_dict()

    }), 201
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    if not data:
        return jsonify({
            "success": False,
            "message": "Request body is required"
        }), 400
    required_fields = ["username", "password"]
    for field in required_fields:
        if field not in data or not data[field]:
            return jsonify({
                "success": False,
                "message": f"{field} is required"
            }), 400
    access_token, error = login_user(
        username=data["username"],
        password=data["password"]
    )
    if error:
        return jsonify({
            "success": False,
            "message": error
        }), 401
    return jsonify({
        "success": True,
        "message": "Login successful",
        "access_token": access_token
    }), 200
@auth_bp.route("/me", methods=["GET"])
@jwt_required()
def me():
    user_id = get_jwt_identity()

    user = get_current_user(user_id)

    if user is None:
        return jsonify({
            "success": False,
            "message": "User not found"
        }), 404

    return jsonify({
        "success": True,
        "data": user.to_dict()
    }), 200