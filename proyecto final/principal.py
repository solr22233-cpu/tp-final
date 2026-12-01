from paquetes.archivos import cargar_datos, guardar_datos
from paquetes.usuarios import login, registrar_usuario
from paquetes.proyectos import menu_proyectos
from paquetes.tablas import menu_tablas
from paquetes.variables import menu_variables
from paquetes.mostrar import menu_mostrar, mostrar_menu_principal, mostrar_menu_acceso
from paquetes.matrices import menu_matrices
from paquetes.estadistica import menu_estadistica
from paquetes.funciones import pedir_opcion

def menu_usuario(datos):
    salir = False
    while salir == False:
        mostrar_menu_principal()
        opcion = pedir_opcion("Elegi una opcion: ", 1, 7)
        if opcion == 1:
            menu_proyectos(datos)
        elif opcion == 2:
            menu_tablas(datos)
        elif opcion == 3:
            menu_variables(datos)
        elif opcion == 4:
            menu_mostrar(datos)
        elif opcion == 5:
            menu_estadistica(datos)
        elif opcion == 6:
            menu_matrices(datos)
        elif opcion == 7:
            print("Chau, nos vemos!")
            salir = True
        if salir == False:
            input("\nApreta Enter para seguir...")
    return None

def main():
    datos = cargar_datos()
    salir = False
    while salir == False:
        mostrar_menu_acceso()
        opcion = pedir_opcion("Elegi una opcion: ", 1, 3)
        if opcion == 1:
            usuario = login(datos)
            if usuario != None:
                menu_usuario(datos)
                guardar_datos(datos)
        elif opcion == 2:
            registrar_usuario(datos)
            guardar_datos(datos)
            input("\nApreta Enter para seguir...")
        elif opcion == 3:
            print("Chau, nos vemos!")
            salir = True
    return None

if __name__ == "__main__":
    main()
