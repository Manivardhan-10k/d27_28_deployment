# import mysql.connector 


# connection=mysql.connector.connect(
#     user="root",
#     host="localhost",#127.0.0.1
#     password="root",
#     port=3306,
#     database="api_db"
# )
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

connection = psycopg2.connect(
    user=os.getenv("USER"),
    host=os.getenv("HOST"),
    password=os.getenv("PASSWORD"),
    port=os.getenv("PORT"),
    database=os.getenv("DATABASE")
)


# cursor = connection.cursor()

# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS employees (
#         emp_id INTEGER NOT NULL,
#         name VARCHAR(100) NOT NULL,
#         department VARCHAR(100) NOT NULL,
#         salary NUMERIC(10,2) NOT NULL,
#         mob VARCHAR(15) PRIMARY KEY
#     )
# """)

# connection.commit()

# print("Employees table created successfully")

# cursor.close()
# connection.close()

#DB
#aws  -> rds -> 
#free-> aiven


# pip install psycopg2
# aiven -> postgres -> pdbc to aiven (postgres)






#SERVER
#aws ->ec2(instance)
#free ->render











