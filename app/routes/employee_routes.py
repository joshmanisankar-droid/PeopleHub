from flask import jsonify,Blueprint,request
from marshmallow import ValidationError
from app.schemas.employee_schema import EmployeeSchema
from flask_jwt_extended import jwt_required
from app.utils.decorators import admin_required
from flask import current_app
from app.services.employee_services import (
    get_all_employees,
    get_employee_by_id,
    create_employee,
    update_employee,
    delete_employee
)
employee_bp=Blueprint(
    "employees",
    __name__,
    url_prefix="/api/v1/employees"
)
employee_schema=EmployeeSchema()
@employee_bp.route("/", methods=["GET"])
@jwt_required()
def get_employees():
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 10, type=int)
    search = request.args.get("search", "", type=str)
    department = request.args.get("department", "", type=str)
    sort = request.args.get("sort", "id", type=str)
    order = request.args.get("order", "asc", type=str)
    employee_data = get_all_employees(page, per_page,search,department,sort,order)
    return jsonify(
        {
            "success": True,
            "page": employee_data["page"],
            "per_page": employee_data["per_page"],
            "total": employee_data["total"],
            "pages": employee_data["pages"],
            "count": len(employee_data["employees"]),
            "data": employee_data["employees"]
        }
    ), 200
@employee_bp.route("/<int:employee_id>",methods=["GET"])
@jwt_required()
def get_employee(employee_id):
    employee=get_employee_by_id(employee_id)
    if employee is None:
        return jsonify(
            {
                "success": False,
                "message": "Employee not found"
            }
        ), 404
    return jsonify(
        {
            "success":True,
            "data":employee
        }
    )
# CREATE EMPLOYEE

@employee_bp.route("/", methods=["POST"])
@jwt_required()
@admin_required
def add_employee():
    try:
        data = employee_schema.load(request.get_json())
    except ValidationError as err:
        return jsonify({
            "success": False,
            "errors": err.messages
        }), 400

    employee = create_employee(data)
    current_app.logger.info(
        f"Employee created: {employee['first_name']} {employee['last_name']} (ID: {employee['id']})"
    )
    return jsonify({
        "success": True,
        "message": "Employee created successfully",
        "data": employee
    }), 201
@employee_bp.route("/<int:employee_id>", methods=["PUT"])
@jwt_required()
def edit_employee(employee_id):
    try:
        data = employee_schema.load(request.get_json())
    except ValidationError as err:
        return jsonify({
            "success": False,
            "errors": err.messages
        }), 400
    employee = update_employee(employee_id, data)
    if employee is None:
        return jsonify({
            "success": False,
            "message": "Employee not found"
        }), 404
    return jsonify({
        "success": True,
        "message": "Employee updated successfully",
        "data": employee
    }), 200
@employee_bp.route("/<int:employee_id>", methods=["DELETE"])
@jwt_required()
def remove_employee(employee_id):
    deleted = delete_employee(employee_id)
    if not deleted:
        return jsonify({
            "success": False,
            "message": "Employee not found"
        }), 404
    current_app.logger.info(f"Deleted employee with id {employee_id}")
    return jsonify({
        "success": True,
        "message": "Employee deleted successfully"
    }), 200