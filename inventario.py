class Inventario:
    def __init__(self):
        self.items = []

    def agregar(self,item):
        self.items.append(item)
        print(f"{item.nombre} agregado al inventario.")

    def lista(self):
        if not self.items:
            print('El inventario esta vacio.')
        for i,item in enumerate (self.items, star=1):
            print(f"{i}. {item.nombre}")

    def esta_vacio(self):
        return len(self.items) ==0

    def sacar(self,numero):
        return self.items.pop(numero - 1)

    

