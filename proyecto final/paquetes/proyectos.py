from paquetes.funciones import pedir_texto, pedir_opcion
from paquetes.validaciones import mi_largo

def listar_proyectos(datos):
    print("\n--- PROYECTOS ---")
    if mi_largo(datos["proyectos"]) == 0:
        print("No hay proyectos.")
    else:
        i = 0
        while i < mi_largo(datos["proyectos"]):
            print(str(i + 1) + ". " + datos["proyectos"][i]["nombre"] + " - " + str(mi_largo(datos["proyectos"][i]["tablas"])) + " tabla/s")
            i = i + 1
    return None

def crear_proyecto(datos):
    nombre = pedir_texto("Nombre del proyecto: ")
    existe = False
    i = 0
    while i < mi_largo(datos["proyectos"]):
        if datos["proyectos"][i]["nombre"] == nombre:
            existe = True
        i = i + 1
    if existe == True:
        print("Error: ya existe un proyecto con ese nombre.")
    else:
        nuevo = {}
        nuevo["nombre"] = nombre
        nuevo["tablas"] = []
        datos["proyectos"] = datos["proyectos"] + [nuevo]
        print("Proyecto creado.")
    return None

def elegir_proyecto(datos):
    resultado = None
    if mi_largo(datos["proyectos"]) == 0:
        print("No hay proyectos. Crea uno primero.")
    else:
        listar_proyectos(datos)
        idx = pedir_opcion("Elegi proyecto (numero): ", 1, mi_largo(datos["proyectos"]))
        resultado = datos["proyectos"][idx - 1]
    return resultado

def menu_proyectos(datos):
    print("\n--- PROYECTOS ---")
    print("1. Crear proyecto")
    print("2. Listar proyectos")
    opcion = pedir_opcion("Elegi: ", 1, 2)
    if opcion == 1:
        crear_proyecto(datos)
    elif opcion == 2:
        listar_proyectos(datos)
    return None
