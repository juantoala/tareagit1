class Cliente:
    def __init__(self, nombre: str, apellido: str, genero: str, ocupacion: str):
        self._nombre = nombre
        self._apellido = apellido
        self._genero = genero
        self._ocupacion = ocupacion

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        self._nombre = nuevo_nombre

    @property
    def apellido(self):
        return self._apellido

    @apellido.setter
    def apellido(self, nuevo_apellido):
        self._apellido = nuevo_apellido

    @property
    def genero(self):
        return self._genero

    @genero.setter
    def genero(self, nuevo_genero):
        self._genero = nuevo_genero

    @property
    def ocupacion(self):
        return self._ocupacion

    @ocupacion.setter
    def ocupacion(self, nueva_ocupacion):
        self._ocupacion = nueva_ocupacion

    def __str__(self):
        return f'Cliente [{self.__dict__}]'


if __name__ == '__main__':
    cliente1 = Cliente(nombre="José", apellido="Mendoza", genero="M", ocupacion="Estudiante")

    print(f"Nombre del cliente: {cliente1.nombre}")

    cliente1.ocupacion = "Licenciado"

    print(cliente1)