from db import db
from Platillo import Plato_Fuerte, Postre
from Chef import Chef
from Orden import Orden



class Restaurate:
    def __init__(self, db):
        self.db = db

    def start(self):

        while True:
            self.definir_objetos()
            menu = input("Bienvenido al MetroTaste, seleccione una opcion\n1-Mostrar menu de Platillos\n2-Chefs\n3-Listar pedidos pendientes\n")
            

            if menu == "1":
                for platillo in self.lista_platillos:
                 platillo.show()
                 print()

            if menu == "2":
                for chefs in self.lista_chefs:
                 chefs.show()
                 print()

            if menu == "3":
                id_chef = input("Introduzca el id del encargado:")

                for orden in self.lista_orden:
                   if orden.id_chef_encargado.id == id_chef:
                      orden.show()
                      print()


                      
                   
                   
                    

    def definir_objetos(self):
        dic_platillos = self.db["platillos"]
        dic_chef = self.db["chefs"]
        dic_orden = self.db["ordenes"]

      

        self.lista_chefs = []
        self.lista_platillos = []
        self.lista_orden = []

        for platillos in dic_platillos:
            if platillos["tipo"] == "Plato Fuerte":
                self.lista_platillos.append(Plato_Fuerte(platillos["id"], platillos["nombre"], platillos["tipo"], platillos["ingredientes"], platillos["tiempo_preparacion"], platillos["nivel_picante"], platillos["acompanamiento_sugerido"]))
            else:
                self.lista_platillos.append(Postre(platillos["id"], platillos["nombre"], platillos["tipo"], platillos["ingredientes"], platillos["tiempo_preparacion"], platillos["temperatura_servicio"], platillos["tiempo_reposo"]))

        for chef in dic_chef:
           self.lista_chefs.append(Chef(chef["id"], chef["nombre"], chef["especialidad"], chef["años_experiencia"], chef["nivel_maestria"]))

        for orden in dic_orden:
           
           
           self.chef_encontrado = None
           for chef in self.lista_chefs:
            if chef.id == orden["id_chef_encargado"]:
               self.chef_encontrado = chef

            platillos_asignados = []
           for platillo in self.lista_platillos:
              for asociados in orden["platillos_asociados"]:
                 if platillo.id == asociados:
                    platillos_asignados.append(platillo)

           self.lista_orden.append(Orden(orden["numero_orden"], orden["mesa"], orden["hora_pedido"], self.chef_encontrado, platillos_asignados, orden["entregado"], orden["comentario"]))

        
           
           

            
              

           



           

                 
           




