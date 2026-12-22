# import mysql.connector 


# connection=mysql.connector.connect(
#     user="root",
#     host="localhost",#127.0.0.1
#     password="root",
#     port=3306,
#     database="api_db"
# )




import psycopg2

connection = psycopg2.connect(
    user="avnadmin",
    host="pg-36fe7ab9-manivardhan-b2b5.k.aivencloud.com",  # 127.0.0.1
    password="AVNS_7vE73JcGbZT0p_gXQVH",
    port=28723,
    database="defaultdb"
)


print("connected to cloud db")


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











