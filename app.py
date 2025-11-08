import tkinter as tk


from db.db_mysql import DBMySql
from model.usuario_model import UsuarioModel
from controller.usuario_controller import UsuarioController

class AppMain:
    def __init__(self):
       self._inicialize_view()
    
    def _inicialize_view(self):
        self.root = tk.Tk()
        self.root.title("Gestion de productos de ventas")
        self.root.minsize(width=850,height=450)
        self.root.state("zoomed")
        self._inicialize_db()
        
        self.root.mainloop()

    def _inicialize_db(self):
        self._mysql = DBMySql(user="root",password="root",host="localhost",database="dbproductos")
        
        self._open_connection()

        self._user_model = UsuarioModel(self._mysql)
        self._user_controller = UsuarioController(self._user_model,self.root)

    def _open_connection(self):
        if self._mysql.STATECONECTION:
            print("Se establecio conexión correctamente")
        else:
            print("No se establecio conexión correctamente")
    

    

if __name__ =="__main__":
    _ = AppMain()