from model.entities.usuario_entity import UsuarioEntity

class UsuarioModel:
    def __init__(self,instance_db):
        self._db = instance_db

    def insert_usuario(self,entity:UsuarioEntity):
        tp = (entity.username,entity.password)
        self._db.insert_db(consulta="sp_insertar_usuario",params=tp)

    def get_data_usuario(self)-> UsuarioEntity:
        data = self._db.get_data_db(consulta = "sp_listar_usuarios")
        data_usuario = [] 
        for row in data:
            entity = UsuarioEntity()
            entity.id_usuario=int(row[0])
            entity.username = row[1]
            entity.password = row[2]
            data_usuario.append(entity)
        
        return data_usuario
    
    def update_usuario(self,entity:UsuarioEntity):
        tp = (entity.id_usuario,entity.username,entity.password)
        self._db.insert_db(consulta="sp_actualizar_usuario",params=tp)

    def delete_usuario(self,id):
        self._db.delete_db(consulta="sp_eliminar_usuario",id=id)
    
    def validate_user_password(self,username,password):
        tp = (username,password)
        data = self._db.get_by_data(consulta="sp_validar_credenciales",params=tp)
        print(data)
        if data[0][0]==1:
            return True
        else:
            return False