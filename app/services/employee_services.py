from app.extensions import db
from app.models.employee import Employee
from sqlalchemy import or_

def get_all_employees(page=1, per_page=10, search="",department="",sort="id",order="asc"):
    query = Employee.query
        # Search
    if search:
        query = query.filter(
            or_(
                Employee.first_name.ilike(f"%{search}%"),
                Employee.last_name.ilike(f"%{search}%")
            )
        )
    # Department Filter
    if department:
        query = query.filter(
            Employee.department == department
        )
    allowed_sort_fields = {
        "id": Employee.id,
        "first_name": Employee.first_name,
        "last_name": Employee.last_name,
        "department": Employee.department,
        "designation": Employee.designation
    }
    sort_column = allowed_sort_fields.get(sort, Employee.id)
    if order.lower() == "desc":
        query = query.order_by(sort_column.desc())
    else:
        query = query.order_by(sort_column.asc())
    pagination = query.paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )
    return {
        "employees": [employee.to_dict() for employee in pagination.items],
        "page": pagination.page,
        "per_page": pagination.per_page,
        "total": pagination.total,
        "pages": pagination.pages
    }



def get_employee_by_id(employee_id):
    employee = Employee.query.get(employee_id)
    if employee:
        return employee.to_dict()
    return None

def create_employee(data):
    employee = Employee(
        first_name=data["first_name"],
        last_name=data["last_name"],
        department=data["department"],
        designation=data["designation"]
    )

    db.session.add(employee)
    db.session.commit()
    return employee.to_dict()

def update_employee(employee_id, data):
    employee = Employee.query.get(employee_id)
    if employee is None:
        return None
    employee.first_name = data.get("first_name", employee.first_name)
    employee.last_name = data.get("last_name", employee.last_name)
    employee.department = data.get("department", employee.department)
    employee.designation = data.get("designation", employee.designation)
    db.session.commit()
    return employee.to_dict()

def delete_employee(employee_id):
    employee = Employee.query.get(employee_id)
    if employee is None:
        return False
    db.session.delete(employee)
    db.session.commit()
    return True