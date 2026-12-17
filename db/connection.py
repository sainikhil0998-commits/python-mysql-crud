import pymysql

def get_connection():
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='root_1234',
        database='agenticdb'
    )
    return connection