from paquetes.funciones import pedir_opcion, mi_suma, mi_maximo, mi_minimo, mi_promedio, potencia, raiz_nesima, ordenar_lista
from paquetes.proyectos import elegir_proyecto
from paquetes.tablas import elegir_tabla, es_columna_texto
from paquetes.validaciones import es_par, es_primo, es_multiplo, es_numero_texto, mi_largo

def contar_recursivo(lista, indice, valor):
    resultado = 0
    if indice < mi_largo(lista):
        if lista[indice] == valor:
            resultado = 1 + contar_recursivo(lista, indice + 1, valor)
        else:
            resultado = contar_recursivo(lista, indice + 1, valor)
    return resultado

def suma_recursiva(lista, indice):
    resultado = 0
    if indice < mi_largo(lista):
        resultado = lista[indice] + suma_recursiva(lista, indice + 1)
    return resultado

def extraer_columna(tabla, col):
    lista = []
    if es_columna_texto(tabla["columnas"][col]) == False:
        r = 0
        while r < mi_largo(tabla["filas"]):
            val = tabla["filas"][r][col]
            texto = str(val)
            if es_numero_texto(texto) == True:
                lista = lista + [float(texto)]
            r = r + 1
    return lista

def menu_estadistica(datos):
    print("\n--- ESTADISTICA ---")
    proyecto = elegir_proyecto(datos)
    if proyecto == None:
        return None
    tabla = elegir_tabla(proyecto)
    if tabla == None:
        return None
    c = 0
    while c < mi_largo(tabla["columnas"]):
        print(str(c + 1) + ". " + tabla["columnas"][c])
        c = c + 1
    col = pedir_opcion("Elegi columna para estadistica: ", 1, mi_largo(tabla["columnas"]))
    lista = extraer_columna(tabla, col - 1)
    if mi_largo(lista) == 0:
        print("Esa columna no tiene numeros.")
        return None
    print("\n--- RESULTADOS para " + tabla["columnas"][col - 1] + " ---")
    print("Cantidad de datos: " + str(mi_largo(lista)))
    print("Suma (recursiva): " + str(suma_recursiva(lista, 0)))
    print("Maximo: " + str(mi_maximo(lista)))
    print("Minimo: " + str(mi_minimo(lista)))
    print("Promedio aritmetico: " + str(mi_promedio(lista)))
    producto = 1
    i = 0
    while i < mi_largo(lista):
        if lista[i] > 0:
            producto = producto * lista[i]
        i = i + 1
    geo = raiz_nesima(producto, mi_largo(lista))
    print("Promedio geometrico: " + str(geo))
    prom = mi_promedio(lista)
    suma_cuadrados = 0
    i = 0
    while i < mi_largo(lista):
        dif = lista[i] - prom
        suma_cuadrados = suma_cuadrados + dif * dif
        i = i + 1
    varianza = suma_cuadrados / mi_largo(lista)
    desvio = raiz_nesima(varianza, 2)
    print("Varianza: " + str(varianza))
    print("Desvio estandar: " + str(desvio))
    print("Rango: " + str(mi_maximo(lista) - mi_minimo(lista)))
    ordenada = ordenar_lista(lista)
    if es_par(mi_largo(ordenada)) == True:
        mediana = (ordenada[mi_largo(ordenada) // 2 - 1] + ordenada[mi_largo(ordenada) // 2]) / 2
    else:
        mediana = ordenada[mi_largo(ordenada) // 2]
    print("Mediana: " + str(mediana))
    print("Primer cuartil: " + str(ordenada[mi_largo(ordenada) // 4]))
    print("Tercer cuartil: " + str(ordenada[(mi_largo(ordenada) * 3) // 4]))
    print("\nFrecuencias:")
    vistos = []
    i = 0
    while i < mi_largo(lista):
        ya = False
        j = 0
        while j < mi_largo(vistos):
            if vistos[j] == lista[i]:
                ya = True
            j = j + 1
        if ya == False:
            vistos = vistos + [lista[i]]
            cant = contar_recursivo(lista, 0, lista[i])
            print(str(lista[i]) + " aparece " + str(cant) + " veces. Par: " + str(es_par(int(lista[i]))) + " Primo: " + str(es_primo(int(lista[i]))) + " Multiplo de 2: " + str(es_multiplo(int(lista[i]), 2)))
        i = i + 1
    return None
