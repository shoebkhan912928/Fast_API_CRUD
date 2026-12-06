import mysql.connector
def get_connection():
    connection=mysql.connector.connect(
        host="localhost",
        user="root",
        password="@shoeb0786",
        database="ashokit"
    )
    return connection
def get_students():
    connection=get_connection()
    coursor=connection.cursor(dictionary=True)
    query="select * from students"
    coursor.execute(query)
    students=coursor.fetchall()
    connection.close()
    coursor.close()
    return {
        "status":True,
        "message":"Students fetched successfully",
        "data":students

    }
def get_student_by_id(id):
    connection=get_connection()
    coursor=connection.cursor(dictionary=True)
    query="select * from students where id=%s"
    values=(id,)
    coursor.execute(query,values)
    student=coursor.fetchone()
    connection.close()
    coursor.close()
    if student is None:
        return {
            "status":False,
            "message":"Student not found",
            "data":None
        }
    return {
        "status":True,
        "message":"Student fetched successfully",
        "data":student
    }
def insert_student(student):
    connection=get_connection()
    coursor=connection.cursor()
    query="insert into students(name,course, fee) values(%s,%s,%s)"

    values=(student.name,student.course,student.fee)
    coursor.execute(query, values)
    connection.commit()
    connection.close()
    coursor.close()
    return {
        "status":True,
        "message":"Student inserted successfully",
        "data":student
    }
def update_student(id, student):
    connection=get_connection()
    coursor=connection.cursor()
    query="update students set name=%s, course=%s, fee=%s where id=%s"
    values=(student.name,student.course,student.fee, id)
    coursor.execute(query,values)
    connection.commit()
    connection.close()
    coursor.close()
    return {
        "status":True,
        "message":"Student updated successfully",
        "data":student
    }
def delete_student(id):
    connection=get_connection()
    coursor=connection.cursor()
    query="delete from students where id=%s"
    values=(id,)
    coursor.execute(query,values)
    connection.commit()
    connection.close()
    coursor.close()
    return {
        "status":True,
        "message":"Student deleted successfully"
        
    }