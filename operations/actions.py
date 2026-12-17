from db.connection import get_connection


# 1. INSERT RECORD
def insert(id, name, sal):

    connection = get_connection()
    cursor = connection.cursor()

    sql = "INSERT INTO emp VALUES (%s, %s, %s)"
    values = (id, name, sal)

    cursor.execute(sql, values)
    connection.commit()

    print("Record inserted successfully!")

    cursor.close()
    connection.close()


# 2. UPDATE RECORD
def update(id, sal):

    connection = get_connection()
    cursor = connection.cursor()

    sql = "UPDATE emp SET sal = %s WHERE id = %s"
    values = (sal, id)

    cursor.execute(sql, values)
    connection.commit()

    if cursor.rowcount > 0:
        print("Record updated successfully!")
    else:
        print("Employee ID not found!")

    cursor.close()
    connection.close()


# 3. DELETE RECORD
def delete_record(id):

    connection = get_connection()
    cursor = connection.cursor()

    sql = "DELETE FROM emp WHERE id = %s"

    cursor.execute(sql, (id,))
    connection.commit()

    if cursor.rowcount > 0:
        print("Record deleted successfully!")
    else:
        print("Employee ID not found!")

    cursor.close()
    connection.close()


# 4. DISPLAY RECORD BY ID
def display_record_by_id(id):

    connection = get_connection()
    cursor = connection.cursor()

    sql = "SELECT * FROM emp WHERE id = %s"

    cursor.execute(sql, (id,))

    record = cursor.fetchone()

    if record:
        print("\nEmployee Details")
        print("ID:", record[0])
        print("Name:", record[1])
        print("Salary:", record[2])
    else:
        print("Employee ID not found!")

    cursor.close()
    connection.close()


# 5. DISPLAY ALL RECORDS
def display_all_records():

    connection = get_connection()
    cursor = connection.cursor()

    sql = "SELECT * FROM emp"

    cursor.execute(sql)

    records = cursor.fetchall()

    if records:
        print("\nAll Employee Records")
        print("--------------------------------")

        for record in records:
            print("ID:", record[0],
                  "Name:", record[1],
                  "Salary:", record[2])
    else:
        print("No employee records found!")

    cursor.close()
    connection.close()
