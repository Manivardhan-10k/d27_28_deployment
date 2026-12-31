from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from db import connection
import cloudinary
import cloudinary.uploader

app = FastAPI()


# HOME
@app.get("/")
def default():
    return {"msg": " GOOD MORNING ,WELCOME TO EMPLOYEE MANAGEMENT APP!!"}


# GET ALL EMPLOYEES
@app.get("/all_employees/")
def all_emp():

    cursor = connection.cursor()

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
        print("STEP 1: Starting image upload")

        result = cloudinary.uploader.upload(
            profile_pic.file,
            folder="employee_profiles",
            resource_type="image"
        )

        print("STEP 2: Image uploaded successfully")

        image_url = result["secure_url"]

        cursor.execute(
            """
            INSERT INTO employees
            (emp_id, name, department, salary, mob, profile_pic)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            [
                emp_id,
                name,
                department,
                salary,
                mob,
                image_url
            ]
        )

        print("STEP 3: Employee inserted into PostgreSQL")

        connection.commit()

        print("STEP 4: Transaction committed")

        return {
            "msg": "Employee created successfully",
            "profile_pic": image_url
        }

    except Exception as e:
        connection.rollback()

        print("ERROR OCCURRED:", repr(e))

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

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
