from paquetes.funciones import pedir_texto
from paquetes.validaciones import es_vacio, mi_largo

def buscar_usuario(datos, nombre):
    resultado = None
    i = 0
    while i < mi_largo(datos["usuarios"]):
        if datos["usuarios"][i]["nombre"] == nombre:
            resultado = datos["usuarios"][i]
        i = i + 1
    return resultado

def login(datos):
    print("\n--- INICIO DE SESION ---")
    usuario = None
    intentos = 0
    while intentos < 3 and usuario == None:
        nombre = input("Nombre: ")
        contraseña = input("Contraseña: ")
        if es_vacio(nombre) == True or es_vacio(contraseña) == True:
            print("Error: no puede haber campos vacios.")
        else:
            encontrado = buscar_usuario(datos, nombre)
            if encontrado != None and encontrado["contraseña"] == contraseña:
                print("Bienvenido, " + nombre + "!")
                usuario = encontrado
            else:
                print("Usuario o contraseña incorrectos.")
        intentos = intentos + 1
        if usuario == None and intentos < 3:
            print("Te quedan " + str(3 - intentos) + " intentos.")
    if usuario == None:
        print("Se acabaron los intentos.")
    return usuario

def registrar_usuario(datos):
    print("\n--- REGISTRO ---")
    nombre = pedir_texto("Nuevo nombre: ")
    existe = buscar_usuario(datos, nombre)
    if existe != None:
        print("Error: ese usuario ya existe.")
    else:
        contraseña = pedir_texto("Nueva contraseña (minimo 4): ")
        while mi_largo(contraseña) < 4:
            print("Error: minimo 4 caracteres.")
            contraseña = pedir_texto("Nueva contraseña (minimo 4): ")
        nuevo = {}
        nuevo["nombre"] = nombre
        nuevo["contraseña"] = contraseña
        datos["usuarios"] = datos["usuarios"] + [nuevo]
        print("Usuario creado. Ahora inicia sesion.")
    return None
