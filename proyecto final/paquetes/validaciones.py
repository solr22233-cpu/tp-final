def mi_largo(dato):
    total = 0
    i = 0
    while dato[i:i+1] != [] and dato[i:i+1] != "":
        total = total + 1
        i = i + 1
    return total

def validar_rango(valor, minimo, maximo):
    resultado = False
    if valor >= minimo and valor <= maximo:
        resultado = True
    return resultado

def es_par(numero):
    resultado = False
    if numero % 2 == 0:
        resultado = True
    return resultado

def es_multiplo(numero, divisor):
    resultado = False
    if divisor != 0 and numero % divisor == 0:
        resultado = True
    return resultado

def es_primo_rec(numero, divisor):
    resultado = False
    if numero < 2:
        resultado = False
    elif divisor * divisor > numero:
        resultado = True
    elif numero % divisor == 0:
        resultado = False
    else:
        resultado = es_primo_rec(numero, divisor + 1)
    return resultado

def es_primo(numero):
    resultado = es_primo_rec(numero, 2)
    return resultado

def es_vacio(texto):
    resultado = False
    if mi_largo(texto) == 0:
        resultado = True
    return resultado

def es_entero_texto(texto):
    resultado = True
    if mi_largo(texto) == 0:
        resultado = False
    else:
        inicio = 0
        if texto[0] == "-":
            inicio = 1
            if mi_largo(texto) == 1:
                resultado = False
        i = inicio
        while i < mi_largo(texto) and resultado == True:
            if texto[i] < "0" or texto[i] > "9":
                resultado = False
            i = i + 1
    return resultado

def es_numero_texto(texto):
    resultado = True
    puntos = 0
    if mi_largo(texto) == 0:
        resultado = False
    else:
        inicio = 0
        if texto[0] == "-":
            inicio = 1
            if mi_largo(texto) == 1:
                resultado = False
        i = inicio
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
