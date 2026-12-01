from paquetes.funciones import pedir_texto, pedir_entero, pedir_numero, pedir_opcion
from paquetes.proyectos import elegir_proyecto
from paquetes.validaciones import validar_rango, mi_largo

def es_columna_texto(nombre_col):
    resultado = False
    if nombre_col == "Nombre" or nombre_col == "Apellido" or nombre_col == "Materia":
        resultado = True
    return resultado

def crear_tabla(proyecto):
    nombre = pedir_texto("Nombre de la tabla: ")
    cant_col = pedir_entero("Cuantas columnas? (1 a 6): ")
    while validar_rango(cant_col, 1, 6) == False:
        print("Error: entre 1 y 6.")
        cant_col = pedir_entero("Cuantas columnas? (1 a 6): ")
    columnas = []
    i = 0
    while i < cant_col:
        col = pedir_texto("Nombre de columna " + str(i + 1) + ": ")
        columnas = columnas + [col]
        i = i + 1
    tabla = {}
    tabla["nombre"] = nombre
    tabla["columnas"] = columnas
    tabla["filas"] = []
    tabla["nombres_filas"] = []
    print("\n1. Carga secuencial (fila por fila)")
    print("2. Carga distribuida (columna por columna)")
    modo = pedir_opcion("Elegi modo: ", 1, 2)
    cant_filas = pedir_entero("Cuantas filas? (1 a 10): ")
    while validar_rango(cant_filas, 1, 10) == False:
        print("Error: entre 1 y 10.")
        cant_filas = pedir_entero("Cuantas filas? (1 a 10): ")
    if modo == 1:
        r = 0
        while r < cant_filas:
            nombre_fila = pedir_texto("Nombre de fila " + str(r + 1) + " (o - si no tiene): ")
            if nombre_fila == "-":
                nombre_fila = ""
            tabla["nombres_filas"] = tabla["nombres_filas"] + [nombre_fila]
            fila = []
            c = 0
            while c < cant_col:
                if es_columna_texto(columnas[c]) == True:
                    val = pedir_texto("Valor [" + nombre_fila + ", " + columnas[c] + "]: ")
                else:
                    val = pedir_numero("Valor [" + nombre_fila + ", " + columnas[c] + "]: ")
                fila = fila + [val]
                c = c + 1
            tabla["filas"] = tabla["filas"] + [fila]
            r = r + 1
    else:
        r = 0
        while r < cant_filas:
            nombre_fila = pedir_texto("Nombre de fila " + str(r + 1) + " (o - si no tiene): ")
            if nombre_fila == "-":
                nombre_fila = ""
            tabla["nombres_filas"] = tabla["nombres_filas"] + [nombre_fila]
            tabla["filas"] = tabla["filas"] + [[]]
            r = r + 1
        c = 0
        while c < cant_col:
            print("Cargando columna: " + columnas[c])
            r = 0
            while r < cant_filas:
                if es_columna_texto(columnas[c]) == True:
                    val = pedir_texto("Valor fila " + str(r + 1) + ": ")
                else:
                    val = pedir_numero("Valor fila " + str(r + 1) + ": ")
                tabla["filas"][r] = tabla["filas"][r] + [val]
                r = r + 1
            c = c + 1
    proyecto["tablas"] = proyecto["tablas"] + [tabla]
    print("Tabla creada.")
    return None

def elegir_tabla(proyecto):
    resultado = None
    if mi_largo(proyecto["tablas"]) == 0:
        print("Este proyecto no tiene tablas.")
    else:
        i = 0
        while i < mi_largo(proyecto["tablas"]):
            print(str(i + 1) + ". " + proyecto["tablas"][i]["nombre"])
            i = i + 1
        idx = pedir_opcion("Elegi tabla: ", 1, mi_largo(proyecto["tablas"]))
        resultado = proyecto["tablas"][idx - 1]
    return resultado

def menu_tablas(datos):
    print("\n--- TABLAS ---")
    proyecto = elegir_proyecto(datos)
    if proyecto != None:
        crear_tabla(proyecto)
    return None
