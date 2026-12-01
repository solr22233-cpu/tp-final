from paquetes.validaciones import es_entero_texto, es_numero_texto, es_vacio, validar_rango, mi_largo

def pedir_texto(mensaje):
    texto = input(mensaje)
    while es_vacio(texto) == True:
        print("Error: no puede estar vacio.")
        texto = input(mensaje)
    return texto

def pedir_entero(mensaje):
    texto = input(mensaje)
    while es_entero_texto(texto) == False:
        print("Error: tenes que poner un numero entero.")
        texto = input(mensaje)
    resultado = int(texto)
    return resultado

def pedir_numero(mensaje):
    texto = input(mensaje)
    while es_numero_texto(texto) == False:
        print("Error: tenes que poner un numero.")
        texto = input(mensaje)
    resultado = float(texto)
    return resultado

def pedir_opcion(mensaje, minimo, maximo):
    valor = pedir_entero(mensaje)
    while validar_rango(valor, minimo, maximo) == False:
        print("Error: tiene que ser entre " + str(minimo) + " y " + str(maximo) + ".")
        valor = pedir_entero(mensaje)
    return valor

def mi_suma(lista):
    total = 0
    i = 0
    while i < mi_largo(lista):
        total = total + lista[i]
        i = i + 1
    return total

def mi_maximo(lista):
    mayor = lista[0]
    i = 1
    while i < mi_largo(lista):
        if lista[i] > mayor:
            mayor = lista[i]
        i = i + 1
    return mayor

def mi_minimo(lista):
    menor = lista[0]
    i = 1
    while i < mi_largo(lista):
        if lista[i] < menor:
            menor = lista[i]
        i = i + 1
    return menor

def mi_promedio(lista):
    resultado = 0
    if mi_largo(lista) > 0:
        resultado = mi_suma(lista) / mi_largo(lista)
    return resultado

def potencia(base, exponente):
    resultado = 1
    i = 0
    while i < exponente:
        resultado = resultado * base
        i = i + 1
    return resultado

def raiz_nesima(valor, n):
    resultado = 0
    if valor > 0:
        bajo = 0
        alto = valor
        if valor < 1:
            alto = 1
        i = 0
        while i < 60:
            medio = (bajo + alto) / 2
            if potencia(medio, n) < valor:
                bajo = medio
            else:
                alto = medio
            i = i + 1
        resultado = (bajo + alto) / 2
    return resultado

def ordenar_lista(lista):
    nueva = []
    i = 0
    while i < mi_largo(lista):
        nueva = nueva + [lista[i]]
        i = i + 1
    i = 0
    while i < mi_largo(nueva):
        j = 0
        while j < mi_largo(nueva) - 1:
            if nueva[j] > nueva[j + 1]:
                aux = nueva[j]
                nueva[j] = nueva[j + 1]
                nueva[j + 1] = aux
            j = j + 1
        i = i + 1
    return nueva
