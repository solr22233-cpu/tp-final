from paquetes.validaciones import mi_largo

def es_numero_simple(texto):
    resultado = True
    puntos = 0
    if mi_largo(texto) == 0:
        resultado = False
    else:
        i = 0
        if texto[0] == "-":
            i = 1
            if mi_largo(texto) == 1:
                resultado = False
        while i < mi_largo(texto) and resultado == True:
            c = texto[i]
            if c == ".":
                puntos = puntos + 1
                if puntos > 1:
                    resultado = False
            elif c < "0" or c > "9":
                resultado = False
            i = i + 1
    return resultado

def buscar_proyecto(datos, nombre):
    resultado = -1
    i = 0
    while i < mi_largo(datos["proyectos"]):
        if datos["proyectos"][i]["nombre"] == nombre:
            resultado = i
        i = i + 1
    return resultado

def cargar_datos():
    datos = {}
    datos["usuarios"] = []
    datos["proyectos"] = []
    archivo = open("archivos/usuarios.txt", "r")
    lineas = archivo.readlines()
    archivo.close()
    i = 0
    while i < mi_largo(lineas):
        linea = lineas[i]
        if mi_largo(linea) > 1:
            partes = linea.split(";")
            usuario = {}
            usuario["nombre"] = partes[0]
            usuario["contraseña"] = partes[1].split("\n")[0]
            datos["usuarios"] = datos["usuarios"] + [usuario]
        i = i + 1
    if mi_largo(datos["usuarios"]) == 0:
        usuario = {}
        usuario["nombre"] = "admin"
        usuario["contraseña"] = "1234"
        datos["usuarios"] = datos["usuarios"] + [usuario]
    archivo = open("archivos/datos.txt", "r")
    lineas = archivo.readlines()
    archivo.close()
    i = 0
    while i < mi_largo(lineas):
        linea = lineas[i]
        if mi_largo(linea) > 1:
            partes = linea.split("|")
            if mi_largo(partes) >= 3:
                nombre_proy = partes[0]
                nombre_tabla = partes[1]
                columnas = partes[2].split(",")
                filas = []
                nombres_filas = []
                j = 3
                while j < mi_largo(partes):
                    trozo = partes[j].split(":")
                    if mi_largo(trozo) == 2:
                        nombres_filas = nombres_filas + [trozo[0]]
                        valores = trozo[1].split(",")
                        fila = []
                        k = 0
                        while k < mi_largo(valores):
                            texto = valores[k].split("\n")[0]
                            if es_numero_simple(texto) == True:
                                fila = fila + [float(texto)]
                            else:
                                fila = fila + [texto]
                            k = k + 1
                        filas = filas + [fila]
                    j = j + 1
                idx = buscar_proyecto(datos, nombre_proy)
                if idx == -1:
                    proyecto = {}
                    proyecto["nombre"] = nombre_proy
                    proyecto["tablas"] = []
                    datos["proyectos"] = datos["proyectos"] + [proyecto]
                    idx = mi_largo(datos["proyectos"]) - 1
                tabla = {}
                tabla["nombre"] = nombre_tabla
                tabla["columnas"] = columnas
                tabla["filas"] = filas
                tabla["nombres_filas"] = nombres_filas
                datos["proyectos"][idx]["tablas"] = datos["proyectos"][idx]["tablas"] + [tabla]
        i = i + 1
    return datos

def guardar_datos(datos):
    archivo = open("archivos/usuarios.txt", "w")
    i = 0
    while i < mi_largo(datos["usuarios"]):
        archivo.write(datos["usuarios"][i]["nombre"] + ";" + datos["usuarios"][i]["contraseña"] + "\n")
        i = i + 1
    archivo.close()
    archivo = open("archivos/datos.txt", "w")
    p = 0
    while p < mi_largo(datos["proyectos"]):
        proy = datos["proyectos"][p]
        t = 0
        while t < mi_largo(proy["tablas"]):
            tabla = proy["tablas"][t]
            linea = proy["nombre"] + "|" + tabla["nombre"] + "|"
            c = 0
            while c < mi_largo(tabla["columnas"]):
                linea = linea + tabla["columnas"][c]
                if c < mi_largo(tabla["columnas"]) - 1:
                    linea = linea + ","
                c = c + 1
            r = 0
            while r < mi_largo(tabla["filas"]):
                linea = linea + "|" + tabla["nombres_filas"][r] + ":"
                fila = tabla["filas"][r]
                k = 0
                while k < mi_largo(fila):
                    linea = linea + str(fila[k])
                    if k < mi_largo(fila) - 1:
                        linea = linea + ","
                    k = k + 1
                r = r + 1
            archivo.write(linea + "\n")
            t = t + 1
        p = p + 1
    archivo.close()
    return None
