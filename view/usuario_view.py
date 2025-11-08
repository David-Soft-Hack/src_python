import tkinter as tk
from tkinter import ttk



class UsuarioView(tk.Frame):
    def __init__(self,root):
        super().__init__(root)
        self._inicialize()

    def _inicialize(self):
        self.pack(expand=True,fill="both")
        self._title = tk.Label(self, text="Se abrio el contenido de Vista de Usuario",font=("Arial",24))
        self._title.pack(fill="x",expand=False)

        self._view_buttons()
        self._view_table_usuario()

    def _view_buttons(self):
        _button_title = {"btn_1":"Agregar", "btn_2":"Refrescar","btn_3":"Modificar","btn_4":"Eliminar"}
        self.panel_button = tk.Frame(self)
        self.panel_button.pack(fill="x",expand=False)
        _i = 0
        for name,title in _button_title.items():
            #print(f"name: {name} - title: {title}")
            btn = tk.Button(self.panel_button,name=name,text=title,anchor="w",padx=20,pady=8,bg="#444",fg="#fff",font=("Arial",13))
            btn.grid(row=0,column=_i,padx=10,pady=8)
            _i+=1

    def _view_table_usuario(self):
        columnas = ("ID", "Username", "Password")

        self.tree = ttk.Treeview(self, columns=columnas, show="headings")
        self.tree.heading("ID", text="ID_USUARIO")
        self.tree.heading("Username", text="USERNAME")
        self.tree.heading("Password", text="PASSWORD")

        self.tree.column("ID", width=80, anchor="center")
        self.tree.column("Username", width=150, anchor="center")
        self.tree.column("Password", width=300, anchor="center")

        self.tree.pack(expand=True, fill="both")
        
    
