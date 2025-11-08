class UsuarioEntity:
    def __init__(self):
        pass

    @property
    def id_usuario(self) -> int:
        return self._id_usuario

    @id_usuario.setter
    def id_usuario(self,value:int) -> int:
        self._id_usuario = value

    @property
    def username(self) -> str:
        return self._username

    @username.setter
    def username(self, value: str):
        if not isinstance(value, str):
            raise TypeError("El nombre de usuario debe ser una cadena.")
        if len(value) > 20:
            raise ValueError("El nombre de usuario no puede exceder 20 caracteres.")
        self._username = value

    @property
    def password(self) -> str:
        return self._password

    @password.setter
    def password(self, value: str):
        if not isinstance(value, str):
            raise TypeError("La contraseña debe ser una cadena.")
        self._password = value

    def __repr__(self):
        return f"Usuario(id_usuario={self.id_usuario}, username='{self.username}', password='{self.password}')"
