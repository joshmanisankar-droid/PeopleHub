from marshmallow import Schema,fields,validate
class EmployeeSchema(Schema):
    first_name = fields.String(
        required=True,
        validate=validate.Length(min=1, max=50)
    )
    last_name = fields.String(
        required=True,
        validate=validate.Length(min=1, max=50)
    )
    department = fields.String(
        required=True,
        validate=validate.Length(min=1, max=100)
    )
    designation = fields.String(
        required=True,
        validate=validate.Length(min=1, max=100)
    )