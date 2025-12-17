db={ 
  "platillos": [ 
    { 
      "id": "P001", 
      "nombre": "Lomo Saltado", 
      "tipo": "Plato Fuerte", 
      "ingredientes": "lomo de res, cebolla, tomate, papas fritas, arroz blanco", 
      "nivel_picante": "medio", 
      "acompanamiento_sugerido": "arroz", 
      "tiempo_preparacion": 25 
    }, 
    { 
      "id": "P003", 
      "nombre": "Ceviche Mixto", 
      "tipo": "Plato Fuerte", 
      "ingredientes": "pescado blanco, camarones, calamares, jugo de limón, cebolla morada, cilantro", 
      "nivel_picante": "suave", 
      "acompanamiento_sugerido": "choclo y camote", 
      "tiempo_preparacion": 20 
    }, 
    { 
      "id": "P008", 
      "nombre": "Brownie con Helado", 
      "tipo": "Postre", 
      "ingredientes": "brownie de chocolate, helado de vainilla, salsa de chocolate", 
      "temperatura_servicio": "frío", 
      "tiempo_reposo": 30, 
      "tiempo_preparacion": 10 
    }, 
    { 
      "id": "P002", 
      "nombre": "Ají de Gallina", 
      "tipo": "Plato Fuerte", 
      "ingredientes": "pechuga de gallina, ají amarillo, pan, leche, nueces", 
      "nivel_picante": "bajo", 
      "acompanamiento_sugerido": "arroz", 
      "tiempo_preparacion": 35 
    }, 
    { 
      "id": "P007", 
      "nombre": "Tiramisú", 
      "tipo": "Postre", 
      "ingredientes": "bizcochos de soletilla, café, mascarpone, cacao en polvo", 
      "temperatura_servicio": "frío", 
      "tiempo_reposo": 120, 
      "tiempo_preparacion": 15 
    }, 
    { 
      "id": "P004", 
      "nombre": "Arroz con Pato", 
      "tipo": "Plato Fuerte", 
      "ingredientes": "pato, arroz, cerveza negra, culantro, ají amarillo", 
      "nivel_picante": "nulo", 
      "acompanamiento_sugerido": "salsa criolla", 
      "tiempo_preparacion": 40 
    }, 
    { 
      "id": "P009", 
      "nombre": "Causa Rellena", 
      "tipo": "Plato Fuerte", 
      "ingredientes": "papa amarilla, ají amarillo, limón, atún, palta", 
      "nivel_picante": "suave", 
      "acompanamiento_sugerido": "ninguno", 
      "tiempo_preparacion": 25 
    }, 
    { 
      "id": "P010", 
      "nombre": "Picarones", 
      "tipo": "Postre", 
      "ingredientes": "zapallo, camote, harina, miel de chancaca", 
      "temperatura_servicio": "cálido", 
      "tiempo_reposo": 60, 
      "tiempo_preparacion": 20 
    }, 
    { 
      "id": "P011", 
      "nombre": "Seco de Res", 
      "tipo": "Plato Fuerte", 
      "ingredientes": "carne de res, frejoles, arroz, cilantro, cerveza negra", 
      "nivel_picante": "nulo", 
      "acompanamiento_sugerido": "arroz y frejoles", 
      "tiempo_preparacion": 45 
    }, 
    { 
      "id": "P012", 
      "nombre": "Mazamorra Morada", 
      "tipo": "Postre", 
      "ingredientes": "maíz morado, frutas secas, camote, canela, clavo de olor", 
      "temperatura_servicio": "cálido", 
      "tiempo_reposo": 10, 
      "tiempo_preparacion": 25 
    } 
  ], 
  "chefs": [ 
    { 
      "id": "C003", 
      "nombre": "Sofía Morales", 
      "especialidad": "Postres", 
      "años_experiencia": 8, 
      "nivel_maestria": "Maestra Pastelera" 
    }, 
    { 
      "id": "C001", 
      "nombre": "Juan Pérez", 
      "especialidad": "Cocina Peruana", 
      "años_experiencia": 15, 
      "nivel_maestria": "Chef Ejecutivo" 
    }, 
    { 
      "id": "C002", 
      "nombre": "María García", 
      "especialidad": "Cocina Internacional", 
      "años_experiencia": 10, 
      "nivel_maestria": "Sous Chef" 
    } 
  ], 
  "ordenes": [ 
    { 
      "numero_orden": "ORD001", 
      "mesa": 2, 
      "hora_pedido": "19:05", 
      "id_chef_encargado": "C001", 
      "platillos_asociados": ["P001", "P009", "P001", "P012"], 
      "entregado": False, 
      "comentario": "Lomo Saltado sin cebolla" 
    }, 
    { 
      "numero_orden": "ORD002", 
      "mesa": 3, 
      "hora_pedido": "19:10", 
      "id_chef_encargado": "C002", 
      "platillos_asociados": ["P003", "P010", "P003"], 
      "entregado": False, 
      "comentario": "Ceviche Mixto extra picante" 
    }, 
    { 
      "numero_orden": "ORD003", 
      "mesa": 5, 
      "hora_pedido": "19:15", 
      "id_chef_encargado": "C003", 
      "platillos_asociados": ["P008", "P007", "P008"], 
      "entregado": False, 
      "comentario": "Brownie con Helado sin salsa de chocolate" 
    }, 
    { 
      "numero_orden": "ORD004", 
      "mesa": 1, 
      "hora_pedido": "19:20", 
      "id_chef_encargado": "C001", 
      "platillos_asociados": ["P002", "P004", "P011"], 
      "entregado": False, 
      "comentario": "Ají de Gallina sin nueces" 
    }, 
    { 
      "numero_orden": "ORD005", 
      "mesa": 4, 
      "hora_pedido": "19:25", 
      "id_chef_encargado": "C002", 
      "platillos_asociados": ["P009", "P001", "P009"], 
      "entregado": False, 
      "comentario": "Causa Rellena sin palta" 
    }, 
    { 
      "numero_orden": "ORD006", 
      "mesa": 6, 
      "hora_pedido": "19:30", 
      "id_chef_encargado": "C003", 
      "platillos_asociados": ["P010", "P012", "P008"], 
      "entregado": False, 
      "comentario": "Picarones con miel extra" 
    } 
  ] 
}