import mysql.connector as db
import sys

class DBMySql:
    #REPRESENTA EL ESTADO DE LA CONEXIÓN
    STATECONECTION=None

    # region CONSTRUCTOR DE LA CLASE
    def __init__(self,user,password,host,database, port=3306):
        try:
            self._conexion= db.connect(
                                user = user,
                                password = password,
                                host =host,
                                port = port,
                                database = database)
            
            if self._conexion.is_connected():
                self.STATECONECTION =True
                self._open()

        except Exception as e:
            print(f"Error en la conexión: {e}")
            self.STATECONECTION = False
    # endregion


    # region METODOS PRIVADOS
    def _open(self):
        try:
            self._cursor = self._conexion.cursor()
            #print("Se creo correctamnte el cursor")
        except Exception as e:
             print(f"Error en la activación del comando: {e}")
             self._close()

    def _close(self):
        if self._cursor is not None:
            self._cursor.close()
    # endregion
    

    #region METODOS GENERICOS PARA CONSULTAS A LA BASE DE DATOS
    def insert_db(self,consulta,params:tuple=None):
        try:
            self._open()
            self._cursor.callproc(consulta, params)
            self._conexion.commit()
        except Exception as e:
            print(f"Error en el insert: {e}")
        finally:
            self._close()

    def update_db(self,consulta,params:tuple=None):
        try:
            self._open()
            self._cursor.callproc(consulta, params)
            self._conexion.commit()
        except Exception as e:
            print(f"Error en el update: {e}")
        finally:
            self._close()

    def delete_db(self,consulta,id):
        try:
            self._open()
            self._cursor.callproc(consulta, (id,))
            self._conexion.commit()
        except Exception as e:
            print(f"Error en la activación del comando: {e}")
        finally:
            self._close()

    def get_data_db(self,consulta):
        try:
            self._open()
            self._cursor.callproc(consulta)
            data =[]
            for result in self._cursor.stored_results():
                for row in result.fetchall():
                    data.append(row)

            return data
        except Exception as e:
            print(f"Error en el getData: {e}")
            return []
        finally:
            self._close()

    def get_by_data(self, consulta,params):
        try:
            self._open()
            self._cursor.callproc(consulta,params)
            data =[]
            for result in self._cursor.stored_results():
                for row in result.fetchall():
                    data.append(row)

            return data
        except Exception as e:
            print(f"Error en el get_row_data: {e}") 
        finally:
            self._close()

    #endregion