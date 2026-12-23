from inventario import Intentario

class Personaje:
    def __init__(self,nombre,salud):
        self.nombre = nombre
        self.salud = salud

    def usar(self):
        print(f"Ataque con {self.nombre}")
        return self.daño
          