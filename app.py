from db.db_mysql import DBMySql

class AppMain:
    def __init__(self):
        self._mysql = DBMySql(user="root",password="root",host="localhost",database="dbproductos")
        self._open_connection()

    def _open_connection(self):
        if self._mysql.STATECONECTION:
            print("Se establecio conexión correctamente")
        else:
            print("No se establecio conexión correctamente")


if __name__ =="__main__":
    _ = AppMain()