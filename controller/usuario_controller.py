import tkinter as tk
from tkinter import messagebox as msg
from view.usuario_view import UsuarioView
from view.sub_view.usuario_insert_view import UsuarioInsertView
from view.sub_view.usuario_update_view import UsuarioUpdateView
from view.sub_view.login_view import LoginView
from model.entities.usuario_entity import UsuarioEntity


class UsuarioController:
    def __init__(self, model,root):
        self._root = root

        self.model = model
        
        self._root.after(5,self._iniciar_login)

    def _iniciar_login(self):
        _login = LoginView(self._root)
        _login.protocol("WM_DELETE_WINDOW", lambda instance=_login: self._cerrar_login(instance))
        _login.btn_validar_usuario.config(command=lambda instance=_login: self._abrir_vista_usuario(instance))
        self._root.wait_window(_login)

    def _cerrar_login(self,instance):
        instance.destroy()
        self._root.destroy()

    def _inicialize_events(self):
        _buttons = self.view.panel_button.winfo_children()

        for btn in _buttons:
            if isinstance(btn,tk.Button):
                if btn.winfo_name() =="btn_1":
                    btn.config(command=self._on_insert)
                elif btn.winfo_name() =="btn_2":
                    btn.config(command=self._on_refresh)
                elif btn.winfo_name() =="btn_3":
                    btn.config(command=self._on_modify_user)
                elif btn.winfo_name() =="btn_4":
                    btn.config(command=self._on_delete_user)

    def _abrir_vista_usuario(self,instance):
        user_name =instance.username_entry.get()
        password =  instance.password_entry.get()

        if user_name is not "" and password is not "":
            
            result = self.model.validate_user_password(user_name,password) 
            if result:
                self.view = UsuarioView(self._root)
                self._inicialize_events()
                instance.destroy()
            else:
                msg.showerror("Error", "El usuario que ingresaste no es valido")
            
        else:
            msg.showwarning("Advertencia","Los campos usario y contraseña debe pueden estar vacios")
           #self._cerrar_login(instance=instance)


    def _get_data(self):
        _columns= self.view.tree.get_children()
        if _columns: #Eliminamos lo que ya existe
            self.view.tree.delete(*_columns) #El * permite pasarle una tupla

        #Agregamos los valores
        _data = self.model.get_data_usuario()
        for value in _data:
            self.view.tree.insert("","end",values=(value.id_usuario,value.username,value.password))
    

    def _on_refresh(self):
            self._get_data()
       
    def _on_insert(self):
            _usuario_insert_subview = UsuarioInsertView(self._root)
            _usuario_insert_subview.btn_agregar.config(command=lambda u =_usuario_insert_subview: self._on_insert_db(u.username_entry.get(),u.password_entry.get(),u))
            self._root.wait_window(_usuario_insert_subview)
            _usuario_insert_subview.destroy()
            self._get_data()

    def _on_insert_db(self,username,password, instance):
        _entry = UsuarioEntity()
        _entry.id_usuario = 0
        _entry.username = username
        _entry.password = password
        # print(username)
        self.model.insert_usuario(_entry)
        msg.showinfo("Mensaje","Se registro correctamente tu usuario")
        instance.username_entry.delete(0,"end")
        instance.password_entry.delete(0,"end")
    def _on_modify_db(self,id,username,password,instance):
        _entry = UsuarioEntity()
        _entry.id_usuario = id
        _entry.username= username
        _entry.password = password
        self.model.update_usuario(_entry)
        instance.destroy()

    def _on_modify_user(self):
        user_selection= self.view.tree.selection()
        if user_selection:
            id_selected = user_selection[0]
            row = self.view.tree.item(id_selected)
            data =row["values"]
            user = UsuarioEntity()
            user.id_usuario = data[0]
            user.username = data[1]
            user.password =str(data[2])
            
            _usuario_update_subview = UsuarioUpdateView(self._root,user)
            _usuario_update_subview.btn_actualizar.config(command=lambda u=_usuario_update_subview: self._on_modify_db(user.id_usuario,u.username_entry.get(),u.password_entry.get(),u))
            self._root.wait_window(_usuario_update_subview)
            _usuario_update_subview.destroy()
            self._get_data()
        else:
            msg.showwarning("Error","No se ha seleccionado ningun registro de la tabla")

    def _on_delete_user(self):
        user_selection= self.view.tree.selection()
        if user_selection:
            id_selected = user_selection[0]
            row = self.view.tree.item(id_selected)
            data =row["values"]
            _id = data[0]
            #print(f"ID: {_id}")
            self.model.delete_usuario(_id)
            self._get_data()
        else:
            msg.showwarning("Error","No se ha seleccionado ningun registro de la tabla")