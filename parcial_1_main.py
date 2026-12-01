
from parcial_1_biblioteca import *


def opcion_1():
    return cargar_datos()


def opcion_2(legajos, nombres, generos, notas1, notas2, promedios):
    recorrer_estudiantes(legajos, nombres, generos, notas1, notas2, promedios)


def opcion_3(notas1, notas2):
    promedios = calcular_promedios(notas1, notas2)

    print("PROMEDIOS CALCULADOS")

    for i in range(len(promedios)):
        print("Estudiante", i + 1, ":", round(promedios[i], 2))

    return promedios


def opcion_4(legajos, nombres, generos, notas1, notas2, promedios):
    ordenar(legajos, nombres, generos, notas1, notas2, promedios, "DESC")

    print("\nESTUDIANTES ORDENADOS POR PROMEDIO DESCENDENTE")

    recorrer_estudiantes(legajos, nombres, generos, notas1, notas2, promedios)


def opcion_5(legajos, nombres, generos, notas1, notas2, promedios):
    mayor = buscar_mayor_promedio(promedios)

    print("\nESTUDIANTE/S CON MAYOR PROMEDIO:", mayor)

    recorrer_estudiantes(
        legajos, nombres, generos, notas1, notas2,
        promedios, "promedio", mayor
    )


def opcion_6(legajos, nombres, generos, notas1, notas2, promedios):
    legajo = input("\nIngrese el legajo que desea buscar: ")

    while not validar_legajo(legajo):
        legajo = input("Legajo invalido. Ingrese nuevamente: ")

    legajo = int(legajo)

    encontrado = recorrer_estudiantes(
        legajos, nombres, generos, notas1, notas2,
        promedios, "legajo", legajo
    )

    if not encontrado:
        print("\nNo se encontro ningun estudiante con ese legajo.")


def opcion_7():
    print("\nSaliendo del programa...")
    return False


def menu():
    legajos = []
    nombres = []
    generos = []
    notas1 = []
    notas2 = []
    promedios = []

    cargado = False
    continuar = True

    while continuar:

        print("\n--------- MENU PRINCIPAL ---------")
        print("1 - Cargar datos")
        print("2 - Mostrar todos los estudiantes")
        print("3 - Calcular promedios")
        print("4 - Ordenar por promedio DESC")
        print("5 - Mostrar estudiante/s con mayor promedio")
        print("6 - Buscar estudiante por legajo")
        print("7 - Salir")

        opcion = input("\nIngrese una opcion: ")

        if opcion == "1":
            legajos, nombres, generos, notas1, notas2 = opcion_1()
            promedios = []
            cargado = True

        elif not cargado:
            print("\nPrimero debe cargar los datos (opcion 1).")

        elif opcion == "2":
            opcion_2(legajos, nombres, generos, notas1, notas2, promedios)

        elif opcion == "3":
            promedios = opcion_3(notas1, notas2)

        elif opcion == "4":
            if len(promedios) == 30:
                opcion_4(legajos, nombres, generos, notas1, notas2, promedios)
            else:
                print("\nPrimero debe calcular los promedios (opcion 3).")

        elif opcion == "5":
            if len(promedios) == 30:
                opcion_5(legajos, nombres, generos, notas1, notas2, promedios)
            else:
                print("\nPrimero debe calcular los promedios (opcion 3).")

        elif opcion == "6":
            opcion_6(legajos, nombres, generos, notas1, notas2, promedios)

        elif opcion == "7":
            continuar = opcion_7()

        else:
            print("\nOpcion incorrecta.")


menu()
