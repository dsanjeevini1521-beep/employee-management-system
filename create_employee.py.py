import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sanju@221",
    database="college"
)

mycursor = mydb.cursor()

sql = "INSERT INTO Employee (id, name, salary) VALUES (%s, %s, %s)"

values = (101, "Sanjeevini", 25000)

mycursor.execute(sql, values)

mydb.commit()

print("Employee data inserted successfully!")

mydb.close()
