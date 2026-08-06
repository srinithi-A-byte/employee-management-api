from app.schemas.employee_schema import validate_employee



data = {

    "name":"",
    "email":"abc",
    "salary":-100

}



result = validate_employee(data)


print(result)