def validar_genero(genero):
    while genero !="F" or genero !="M" or genero!="X":
        genero=input("ingrese un genero valido(F/M/X): ")


def validar_nota(nota):
    while nota.isdigit()== True and nota >= 1 and nota <=10 :
        nota=input("ingrese un numero entre (1 y 10): ")
        return nota


def cargar_legajo():
    legajo = int(input("Ingrese el legajo: "))
   # while legajo.isdigit == False:
    #    legajo =int(input("Legajo invalido. Ingrese nuevamente: ")
    return int(legajo)


def cargar_nombre():
    nombre = input("ingrese su nombre y apellido: ")
    return nombre


def cargar_genero():
    genero = input("ingrese su genero (F/M/X): ")
    validar_genero(genero)
    return genero


def cargar_nota():
    nota = (input("Ingrese una nota entre (1 y 10): "))
    validar_nota(nota)

    return int(nota)


def cargar_datos():
    legajos = []
    nombres = []
    generos = []
    notas1 = []
    notas2 = []

    for i in range(30):
        print("ESTUDIANTE", i + 1)

        legajos.append(cargar_legajo())
        nombres.append(cargar_nombre())
        generos.append(cargar_genero())
        notas1.append(cargar_nota())
        notas2.append(cargar_nota())

    return legajos, nombres, generos, notas1, notas2


def mostrar_elemento(legajos, nombres, generos, notas1, notas2, promedios, i):
    print("Legajo:", legajos[i])
    print("Apellido y nombre:", nombres[i])
    print("Genero:", generos[i])
    print("Primer parcial:", notas1[i])
    print("Segundo parcial:", notas2[i])

    if len(promedios) == 30:
        print("Promedio:", promedios[i])


def recorrer_estudiantes(legajos, nombres, generos, notas1, notas2, promedios, criterio="todos", valor=None):
    encontrado = False

    for i in range(len(legajos)):

        if criterio == "todos":
            mostrar_elemento(legajos, nombres, generos, notas1, notas2, promedios, i)
            encontrado = True

        elif criterio == "promedio":
            if promedios[i] == valor:
                mostrar_elemento(legajos, nombres, generos, notas1, notas2, promedios, i)
                encontrado = True

        elif criterio == "legajo":
            if legajos[i] == valor:
                mostrar_elemento(legajos, nombres, generos, notas1, notas2, promedios, i)
                encontrado = True

    return encontrado


def calcular_promedio(nota1, nota2):
    return (nota1 + nota2) / 2


def calcular_promedios(notas1, notas2):
    promedios = []

    for i in range(len(notas1)):
        promedios.append(calcular_promedio(notas1[i], notas2[i]))

    return promedios


def ordenar(legajos, nombres, generos, notas1, notas2, promedios, orden):
    for i in range(len(promedios) - 1):

        for j in range(len(promedios) - 1 - i):

            if orden == "ASC":
                condicion = promedios[j] > promedios[j + 1]

            else:
                condicion = promedios[j] < promedios[j + 1]

            if condicion:
                promedios[j], promedios[j + 1] = promedios[j + 1], promedios[j]
                legajos[j], legajos[j + 1] = legajos[j + 1], legajos[j]
                nombres[j], nombres[j + 1] = nombres[j + 1], nombres[j]
                generos[j], generos[j + 1] = generos[j + 1], generos[j]
                notas1[j], notas1[j + 1] = notas1[j + 1], notas1[j]
                notas2[j], notas2[j + 1] = notas2[j + 1], notas2[j]


def buscar_mayor_promedio(promedios):
    mayor = promedios[0]

    for i in range(1, len(promedios)):
        if promedios[i] > mayor:
            mayor = promedios[i]

    return mayor
