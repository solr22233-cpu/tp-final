from paquetes.funciones import pedir_texto, pedir_numero, pedir_opcion
from paquetes.proyectos import elegir_proyecto
from paquetes.tablas import elegir_tabla, es_columna_texto
from paquetes.validaciones import mi_largo

def menu_variables(datos):
    print("\n--- VARIABLES ---")
    proyecto = elegir_proyecto(datos)
    if proyecto == None:
        return None
    tabla = elegir_tabla(proyecto)
    if tabla == None:
        return None
    print("1. Ver variables (columnas) y su tipo")
    print("2. Agregar variable (columna nueva)")
    print("3. Modificar una fila completa")
    print("4. Modificar una columna completa")
    print("5. Modificar una celda")
    opcion = pedir_opcion("Elegi: ", 1, 5)
    if opcion == 1:
        c = 0
        while c < mi_largo(tabla["columnas"]):
            tipo = "texto"
            if es_columna_texto(tabla["columnas"][c]) == False:
                tipo = "numerica"
            print(tabla["columnas"][c] + " -> tipo: " + tipo)
            c = c + 1
    elif opcion == 2:
        nombre = pedir_texto("Nombre de la nueva variable: ")
        print("Tipo: 1. Numerica  2. Texto")
        tipo = pedir_opcion("Elegi tipo: ", 1, 2)
        tabla["columnas"] = tabla["columnas"] + [nombre]
        r = 0
        while r < mi_largo(tabla["filas"]):
            if tipo == 1:
                val = pedir_numero("Valor para fila " + str(r + 1) + ": ")
            else:
                val = pedir_texto("Valor para fila " + str(r + 1) + ": ")
            tabla["filas"][r] = tabla["filas"][r] + [val]
            r = r + 1
        print("Variable creada.")
    elif opcion == 3:
        print("1. Modificar fila secuencial")
        print("2. Modificar fila distribuida")
        modo = pedir_opcion("Elegi modo: ", 1, 2)
        fila = pedir_opcion("Numero de fila: ", 1, mi_largo(tabla["filas"]))
        c = 0
        while c < mi_largo(tabla["columnas"]):
            if es_columna_texto(tabla["columnas"][c]) == True:
                nuevo = pedir_texto("Nuevo valor para " + tabla["columnas"][c] + ": ")
            else:
                nuevo = pedir_numero("Nuevo valor para " + tabla["columnas"][c] + ": ")
            tabla["filas"][fila - 1][c] = nuevo
            c = c + 1
        print("Fila modificada. Modo: " + str(modo))
    elif opcion == 4:
        print("1. Modificar columna secuencial")
        print("2. Modificar columna distribuida")
        modo = pedir_opcion("Elegi modo: ", 1, 2)
        col = pedir_opcion("Numero de columna: ", 1, mi_largo(tabla["columnas"]))
        r = 0
        while r < mi_largo(tabla["filas"]):
            if es_columna_texto(tabla["columnas"][col - 1]) == True:
                nuevo = pedir_texto("Nuevo valor fila " + str(r + 1) + ": ")
            else:
                nuevo = pedir_numero("Nuevo valor fila " + str(r + 1) + ": ")
            tabla["filas"][r][col - 1] = nuevo
            r = r + 1
        print("Columna modificada. Modo: " + str(modo))
    elif opcion == 5:
        fila = pedir_opcion("Numero de fila: ", 1, mi_largo(tabla["filas"]))
        col = pedir_opcion("Numero de columna: ", 1, mi_largo(tabla["columnas"]))
        if es_columna_texto(tabla["columnas"][col - 1]) == True:
            nuevo = pedir_texto("Nuevo valor: ")
        else:
            nuevo = pedir_numero("Nuevo valor: ")
        tabla["filas"][fila - 1][col - 1] = nuevo
        print("Celda modificada.")
    return None
