import tkinter as tk
from model.entities.usuario_entity import UsuarioEntity
class UsuarioUpdateView(tk.Toplevel):
    def __init__(self,root,entity):
        super().__init__(root)
        self.title("Actualizar usuario")
        self.minsize(width=350,height=250)
        #self.maxsize(width=350,height=250)
        self._model = entity

        self.transient(root)       # Asocia visualmente al padre
        self.grab_set()            # Bloquea interacción con otras ventanas
        self.focus_set()           # Enfoca esta ventana
        self._inicialize()
        self._centrar_ventana(root)

    def _inicialize(self):
        self._username_widget()
        self._password_widget()
        self._button_widget()
        

    def _username_widget(self):
        _panel = tk.Frame(self)
        _panel.pack()
        _username_label = tk.Label(_panel,text="Usuario",anchor="w", padx=5,pady=10)
        _username_label.grid(row=0,column=0)
        self.username_entry=tk.Entry(_panel,width=30)
        self.username_entry.insert(0,self._model.username)
        self.username_entry.grid(row=0,column=1)
    
    def _password_widget(self):
        _panel = tk.Frame(self)
        _panel.pack()
        _password_label = tk.Label(_panel,text="Contraseña",anchor="w", padx=5,pady=10)
        _password_label.grid(row=0,column=0)
        self.password_entry=tk.Entry(_panel,width=30)
        self.password_entry.insert(0,self._model.password)
        self.password_entry.grid(row=0,column=1)
    
    def _button_widget(self):
        self.btn_actualizar = tk.Button(self,text="Modificar",padx=10,pady=10)
        self.btn_actualizar.pack(fill="x", expand=False,padx=10)
    
    def _centrar_ventana(self, padre=None):
        self.update_idletasks()  # Asegura que las dimensiones estén calculadas

        # Dimensiones de la ventana hija
        ancho_hija = self.winfo_width()
        alto_hija = self.winfo_height()

        if padre:
            # Centrar respecto al padre
            x_padre = padre.winfo_x()
            y_padre = padre.winfo_y()
            ancho_padre = padre.winfo_width()
            alto_padre = padre.winfo_height()

            x = x_padre + (ancho_padre // 2) - (ancho_hija // 2)
            y = y_padre + (alto_padre // 2) - (alto_hija // 2)
        else:
            # Centrar en pantalla
            ancho_pantalla = self.winfo_screenwidth()
            alto_pantalla = self.winfo_screenheight()

            x = (ancho_pantalla // 2) - (ancho_hija // 2)
            y = (alto_pantalla // 2) - (alto_hija // 2)

        self.geometry(f"+{x}+{y}")
