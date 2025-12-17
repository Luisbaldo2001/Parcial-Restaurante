class Orden:
    def __init__(self, numero_orden, mesa, hora_pedido, id_chef_encargado, platillos_asociados, entregado, comentario):
        self.numero_orden = numero_orden
        self.mesa = mesa
        self.hora_pedido = hora_pedido
        self.id_chef_encargado = id_chef_encargado
        self.platillos_asociados = platillos_asociados
        self.entregado = entregado
        self.comentario = comentario

    def show(self):
        print(f"Numero de orden: {self.numero_orden}")
        print(f"Mesa: {self.mesa}")
        print(f"Hora del pedido: {self.hora_pedido}")
        print(f"Chef encargado: {self.id_chef_encargado.nombre}")
        print(f"Platillo asociado: ")
        for platillo in self.platillos_asociados:
            print(f"\t {platillo.tiempo} - {platillo.nombre} - ({platillo.ingredientes})")
        print(f"Entregado: {self.entregado}")
        print(f"Comentario: {self.comentario}")


