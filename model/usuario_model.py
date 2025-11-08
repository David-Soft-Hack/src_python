from model.entities.user_entity import UsuarioEntity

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
            
            
        
