from paquetes.funciones import pedir_entero, pedir_numero, pedir_opcion
from paquetes.validaciones import mi_largo

def cargar_matriz_distribuida(nombre):
    print("\nCargar matriz distribuida " + nombre)
    nueva = []
    cant = pedir_entero("Ingrese la cantidad de numeros para " + nombre + ": ")
    i = 0
    while i < cant:
        val = pedir_numero("Ingrese numero " + str(i + 1) + ": ")
        nueva = nueva + [val]
        i = i + 1
    return nueva

def mostrar_matriz(lista1, lista2, lista3):
    print("\n--- MATRICES ---")
    print("lista 1 = " + str(lista1))
    print("lista 2 = " + str(lista2))
    print("lista 3 = " + str(lista3))
    return None

def modificar_matriz(lista1, lista2, lista3):
    print("\n--- MODIFICAR MATRIZ ---")
    print("1. lista 1")
    print("2. lista 2")
    print("3. lista 3")
    cual = pedir_opcion("Ingrese la matriz a modificar: ", 1, 3)
    if cual == 1:
        lista = lista1
    elif cual == 2:
        lista = lista2
    else:
        lista = lista3
    print(str(lista))
    cant = pedir_entero("Ingrese la cantidad a modificar: ")
    i = 0
    while i < cant:
        pos = pedir_opcion("Ingrese el numero a modificar (1 a " + str(mi_largo(lista)) + "): ", 1, mi_largo(lista))
        nuevo = pedir_numero("Ingrese nueva matriz: ")
        lista[pos - 1] = nuevo
        i = i + 1
    if cual == 1:
        lista1 = lista
    elif cual == 2:
        lista2 = lista
    else:
        lista3 = lista
    return lista1, lista2, lista3

def menu_matrices(datos):
    print("\n--- MATRICES ---")
    lista1 = [1, 2, 3]
    lista2 = [4, 5, 6]
    lista3 = [7, 8, 9]
    print("lista 1 = " + str(lista1))
    print("lista 2 = " + str(lista2))
    print("lista 3 = " + str(lista3))
    print("\n1. Cargar matriz distribuida")
    print("2. Mostrar matrices")
    print("3. Modificar matriz")
    opcion = pedir_opcion("Elegi: ", 1, 3)
    if opcion == 1:
        lista1 = cargar_matriz_distribuida("lista 1")
        lista2 = cargar_matriz_distribuida("lista 2")
        lista3 = cargar_matriz_distribuida("lista 3")
        mostrar_matriz(lista1, lista2, lista3)
    elif opcion == 2:
        mostrar_matriz(lista1, lista2, lista3)
    elif opcion == 3:
        lista1, lista2, lista3 = modificar_matriz(lista1, lista2, lista3)
        mostrar_matriz(lista1, lista2, lista3)
    return None
