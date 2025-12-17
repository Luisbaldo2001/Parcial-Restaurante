class Chef:
    def __init__(self, id, nombre, especialidad, anos_experiencia, nivel_maestria):
        self.id = id 
        self.nombre = nombre
        self.especialidad = especialidad
        self.anos_experiencia = anos_experiencia
        self.nivel_maestria = nivel_maestria

    def show(self):
        print(f"Id: {self.id}")
        print(f"Nombre: {self.nombre}")
        print(f"Especialidad: {self.especialidad}")
        print(f"Anos de experiencia: {self.anos_experiencia}")
        print(f"Nivel maestria: {self.nivel_maestria}")

        