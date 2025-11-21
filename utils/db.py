import mysql.connector

def conexion():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="admin",
            port=3306,
            database="Catalogo_venta"
        )
        return conn
    except Exception as e:
        # This line should be indented only one level relative to the 'except'
        # The line the traceback points to: #return{"error": str(e)},500 
        # is likely the commented-out version of the line below.
        return{"error": str(e)},500