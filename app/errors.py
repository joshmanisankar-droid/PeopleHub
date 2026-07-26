from flask import jsonify
from app.extensions import jwt

@jwt.unauthorized_loader
def unauthorized_callback(reason):
        return jsonify({
            "success": False,
            "error": "Unauthorized",
            "message": reason
        }), 401

@jwt.invalid_token_loader
def invalid_token_callback(reason):
        return jsonify({
            "success": False,
            "error": "Invalid Token",
            "message": reason
        }), 401

@jwt.expired_token_loader
def expired_token_callback(jwt_header, jwt_payload):
        return jsonify({
            "success": False,
            "error": "Token Expired",
            "message": "Please log in again."
        }), 401

def register_error_handlers(app):
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            "success": False,
            "error": "Not Found",
            "message": "The requested resource was not found."
        }), 404

    @app.errorhandler(500)
    def internal_server_error(error):
        return jsonify({
            "success": False,
            "error": "Internal Server Error",
            "message": "Something went wrong."
        }), 500
