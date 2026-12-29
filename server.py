
# from fastapi import FastAPI, HTTPException

# from db import connection
# from schema import Employee_model, Update_Employee

# app = FastAPI()


# # HOME
# @app.get("/")
# def default():
#     return {"msg": "WELCOME TO EMPLOYEE MANAGEMENT APP!!"}


# # GET ALL EMPLOYEES
# @app.get("/all_employees/")
# def all_emp():

#     cursor = connection.cursor()

#     try:
#         cursor.execute("SELECT * FROM employees")
#         data = cursor.fetchall()

#         return {"employees": data}

#     finally:
#         cursor.close()


# # ADD EMPLOYEE
# @app.post("/add_emp/")
# def add_employee(emp: Employee_model):

#     emp = emp.model_dump()

#     cursor = connection.cursor()

#     try:
#         cursor.execute(
#             """
#             INSERT INTO employees
#             (emp_id, name, department, salary, mob)
#             VALUES (%s, %s, %s, %s, %s)
#             """,
#             [
#                 emp["emp_id"],
#                 emp["name"],
#                 emp["department"],
#                 emp["salary"],
#                 emp["mob"]
#             ]
#         )

#         connection.commit()

#         return {
#             "msg": "emp created",
#             "data": emp
#         }

#     except Exception:
#         connection.rollback()
#         raise

#     finally:
#         cursor.close()


# # UPDATE EMPLOYEE
# @app.patch("/update_emp/")
# def update_emp(emp: Update_Employee):

#     emp = emp.model_dump()

#     cursor = connection.cursor()

#     try:
#         cursor.execute(
#             "UPDATE employees SET salary=%s WHERE mob=%s",
#             [emp["salary"], emp["mob"]]
#         )

#         if cursor.rowcount == 0:
#             raise HTTPException(
#                 status_code=404,
#                 detail="Employee not found"
#             )

#         connection.commit()

#         return {"msg": "emp updated"}

#     except Exception:
#         connection.rollback()
#         raise

#     finally:
#         cursor.close()


# # DELETE EMPLOYEE
# @app.delete("/delete_emp/{mob}")
# def delete_emp(mob: str):

#     cursor = connection.cursor()

#     try:
#         cursor.execute(
#             "DELETE FROM employees WHERE mob=%s",
#             [mob]
#         )

#         if cursor.rowcount == 0:
#             raise HTTPException(
#                 status_code=404,
#                 detail="Employee not found"
#             )

#         connection.commit()

#         return {"msg": "emp deleted"}

#     except Exception:
#         connection.rollback()
#         raise

#     finally:
#         cursor.close()





















from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from db import connection
import cloudinary
import cloudinary.uploader

app = FastAPI()


# HOME
@app.get("/")
def default():
    return {"msg": "WELCOME TO EMPLOYEE MANAGEMENT APP!!"}


# GET ALL EMPLOYEES
@app.get("/all_employees/")
def all_emp():

    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM employees")
        data = cursor.fetchall()

        return {"employees": data}

    finally:
        cursor.close()


# ADD EMPLOYEE WITH PROFILE PIC

@app.post("/add_emp/")
async def add_employee(
    emp_id: int = Form(...),
    name: str = Form(...),
    department: str = Form(...),
    salary: int = Form(...),
    mob: str = Form(...),
    profile_pic: UploadFile = File(...)
):

    cursor = connection.cursor()

    try:
        # Upload image to Cloudinary
        result = cloudinary.uploader.upload(
            profile_pic.file,
            folder="employee_profiles",
            resource_type="image"
        )

        image_url = result["secure_url"]

        emp = {
            "emp_id": emp_id,
            "name": name,
            "department": department,
            "salary": salary,
            "mob": mob,
            "profile_pic": image_url
        }

        # Insert into MySQL
        cursor.execute(
            """
            INSERT INTO employees
            (emp_id, name, department, salary, mob, profile_pic)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            [
                emp["emp_id"],
                emp["name"],
                emp["department"],
                emp["salary"],
                emp["mob"],
                emp["profile_pic"]
            ]
        )

        connection.commit()

        return {
            "msg": "Employee created successfully",
            "data": emp
        }

    except Exception as e:
        connection.rollback()
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        cursor.close()
        await profile_pic.close()
# UPDATE EMPLOYEE
@app.patch("/update_emp/")
def update_emp(
    mob: str = Form(...),
    salary: float = Form(...)
):

    cursor = connection.cursor()

    try:
        cursor.execute(
            "UPDATE employees SET salary=%s WHERE mob=%s",
            [salary, mob]
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        connection.commit()

        return {"msg": "emp updated"}

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()


# DELETE EMPLOYEE
@app.delete("/delete_emp/{mob}")
def delete_emp(mob: str):

    cursor = connection.cursor()

    try:
        cursor.execute(
            "DELETE FROM employees WHERE mob=%s",
            [mob]
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        connection.commit()

        return {"msg": "emp deleted"}

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
