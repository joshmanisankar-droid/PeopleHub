from flask import Blueprint,jsonify
main_bp=Blueprint(
    "main",
    __name__,
    url_prefix="/api/v1"
)
@main_bp.route("/",methods=["GET"])
def home():
    return jsonify(
        {
            "success":True,
            "message":"Welcome to PeopleHub API",
            "version":"1.0.0"
        }
    ),200
@main_bp.route("/health", methods=["GET"])
def health():
    return jsonify(
        {
            "success": True,
            "status": "healthy"
        }
    ), 200