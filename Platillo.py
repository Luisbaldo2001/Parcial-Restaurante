class Platillo:
    def __init__(self, id, nombre, tipo, ingredientes, tiempo_preparacion):
        self.id = id 
        self.nombre = nombre
        self.tipo = tipo
        self.ingredientes = ingredientes
        self.tiempo = tiempo_preparacion

    def show(self):
        print(f"Id: {self.id}")
        print(f"Nombre: {self.nombre}")
        print(f"Tipo: {self.tipo}")
        print(f"Ingredientes: {self.ingredientes}")
        print(f"Timepo de preparacion: {self.tiempo}")

class Plato_Fuerte(Platillo):
    def __init__(self, id, nombre, tipo, ingredientes, tiempo_preparacion, nivel_picante, acompanamiento_sugerido):
        super().__init__(id, nombre, tipo, ingredientes, tiempo_preparacion)
        self.nivel_picante = nivel_picante
        self.acompanamiento = acompanamiento_sugerido

    def show(self):
        super().show()
        print(f"Nivel de picante: {self.nivel_picante}")
        print(f"Acompanamiento sugerido: {self.acompanamiento}")    

class Postre(Platillo):
    def __init__(self, id, nombre, tipo, ingredientes, tiempo_preparacion, temperatura_servicio, tiempo_reposo):
        super().__init__(id, nombre, tipo, ingredientes, tiempo_preparacion)
        self.temperatura_servicio = temperatura_servicio
        self.tiempo_reposo = tiempo_reposo

    def show(self):
        super().show()
        print(f"Temperatura de Servicio: {self.temperatura_servicio}")
        print(f"Timepo de reposo: {self.tiempo_reposo}")
        

