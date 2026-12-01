from paquetes.funciones import pedir_opcion
from paquetes.proyectos import elegir_proyecto
from paquetes.tablas import elegir_tabla
from paquetes.validaciones import mi_largo

def mostrar_menu_acceso():
    print("=== SISTEMA DE PROCESAMIENTO ESTADISTICO ===")
    print("1. Iniciar sesion")
    print("2. Registrarme como usuario")
    print("3. Salir")
    return None

def mostrar_menu_principal():
    print("\n--- MENU PRINCIPAL ---")
    print("a) 1. Proyectos")
    print("b) 2. Tablas")
    print("c) 3. Variables")
    print("d) 4. Mostrar")
    print("e) 5. Estadistica")
    print("f) 6. Matrices")
    print("g) 7. Salir")
    return None

def ancho_columna(tabla, col):
    mayor = mi_largo(tabla["columnas"][col])
    r = 0
    while r < mi_largo(tabla["filas"]):
        largo = mi_largo(str(tabla["filas"][r][col]))
        if largo > mayor:
            mayor = largo
        r = r + 1
    return mayor

def mostrar_tabla(tabla, columnas_mostrar):
    linea = "| "
    c = 0
    while c < mi_largo(columnas_mostrar):
        idx = columnas_mostrar[c]
        nombre = tabla["columnas"][idx]
        ancho = ancho_columna(tabla, idx)
        linea = linea + nombre
        s = 0
        while s < ancho - mi_largo(nombre):
            linea = linea + " "
            s = s + 1
        linea = linea + " | "
        c = c + 1
    print(linea)
    sep = ""
    i = 0
    while i < mi_largo(linea):
        sep = sep + "-"
        i = i + 1
    print(sep)
    r = 0
    while r < mi_largo(tabla["filas"]):
        linea = "| "
        c = 0
        while c < mi_largo(columnas_mostrar):
            idx = columnas_mostrar[c]
            val = str(tabla["filas"][r][idx])
            ancho = ancho_columna(tabla, idx)
            linea = linea + val
            s = 0
            while s < ancho - mi_largo(val):
                linea = linea + " "
                s = s + 1
            linea = linea + " | "
            c = c + 1
        print(linea)
        r = r + 1
    return None

def menu_mostrar(datos):
    print("\n--- MOSTRAR ---")
    proyecto = elegir_proyecto(datos)
    if proyecto == None:
        return None
    tabla = elegir_tabla(proyecto)
    if tabla == None:
        return None
    print("1. Mostrar tabla completa")
    print("2. Mostrar solo algunas columnas")
    print("3. Mostrar una fila")
    print("4. Filtrar por columna")
    opcion = pedir_opcion("Elegi: ", 1, 4)
    if opcion == 1:
        cols = []
        c = 0
        while c < mi_largo(tabla["columnas"]):
            cols = cols + [c]
            c = c + 1
        mostrar_tabla(tabla, cols)
    elif opcion == 2:
        c = 0
        while c < mi_largo(tabla["columnas"]):
            print(str(c + 1) + ". " + tabla["columnas"][c])
            c = c + 1
        cant = pedir_opcion("Cuantas columnas queres mostrar?: ", 1, mi_largo(tabla["columnas"]))
        cols = []
        i = 0
        while i < cant:
            col = pedir_opcion("Columna " + str(i + 1) + ": ", 1, mi_largo(tabla["columnas"]))
            cols = cols + [col - 1]
            i = i + 1
        mostrar_tabla(tabla, cols)
    elif opcion == 3:
        fila = pedir_opcion("Numero de fila: ", 1, mi_largo(tabla["filas"]))
        cols = []
        c = 0
        while c < mi_largo(tabla["columnas"]):
            cols = cols + [c]
            c = c + 1
        tabla_temp = {}
        tabla_temp["columnas"] = tabla["columnas"]
        tabla_temp["filas"] = [tabla["filas"][fila - 1]]
        mostrar_tabla(tabla_temp, cols)
    elif opcion == 4:
        c = 0
        while c < mi_largo(tabla["columnas"]):
            print(str(c + 1) + ". " + tabla["columnas"][c])
            c = c + 1
        col = pedir_opcion("Filtrar por columna: ", 1, mi_largo(tabla["columnas"]))
        valor = input("Mostrar filas donde esa columna sea igual a: ")
        cols = []
        c = 0
        while c < mi_largo(tabla["columnas"]):
            cols = cols + [c]
            c = c + 1
        r = 0
        while r < mi_largo(tabla["filas"]):
            if str(tabla["filas"][r][col - 1]) == valor:
                tabla_temp = {}
                tabla_temp["columnas"] = tabla["columnas"]
                tabla_temp["filas"] = [tabla["filas"][r]]
                mostrar_tabla(tabla_temp, cols)
            r = r + 1
    return None
