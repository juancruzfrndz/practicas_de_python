MAX_ESTUDIANTES = 30


def validar_nombre():
    """Solicita y valida que el nombre del estudiante no esté vacío y solo reciba letras."""
    while True:
        nombre = input("Ingresa un nombre y apellido: ").strip()
        if nombre and nombre.replace(" ", "").isalpha():
            print("Nombre y apellido válido:", nombre)
            return nombre
        print("Error, ingrese un nombre y apellido válido.")


def validar_genero():
    """Solicita y valida que el género sea F, M o X."""
    genero = input("Ingrese el género (F/M/X): ").upper().strip()

    while genero != "F" and genero != "M" and genero != "X":
        print("Error: debe ingresar F, M o X.")
        genero = input("Ingrese el género (F/M/X): ").upper().strip()

    return genero


def validar_legajo(legajos):
    """Solicita y valida un legajo entero de cinco cifras que no esté repetido."""
    legajo = input("Ingrese el legajo (cinco cifras): ").strip()

    while not legajo.isdigit() or len(legajo) != 5 or int(legajo) in legajos:
        print("Error: ingrese un legajo de 5 cifras que no esté repetido.")
        legajo = input("Ingrese el legajo (cinco cifras): ").strip()

    return int(legajo)


def validar_nota():
    """Solicita y valida una calificación entera entre 1 y 10."""
    nota = input("Ingrese una calificación (1 a 10): ").strip()

    while not nota.isdigit() or int(nota) < 1 or int(nota) > 10:
        print("Error: la calificación debe ser un entero entre 1 y 10.")
        nota = input("Ingrese una calificación (1 a 10): ").strip()

    return int(nota)


def validar_materia():
    """Solicita y valida el número de materia, entre 1 y 5."""
    materia = input("Ingrese el número de materia (1 a 5): ").strip()

    while not materia.isdigit() or int(materia) < 1 or int(materia) > 5:
        print("Error: debe ingresar un número de materia entre 1 y 5.")
        materia = input("Ingrese el número de materia (1 a 5): ").strip()

    return int(materia)


def validar_legajo_para_busqueda():
    """Solicita y valida un legajo de cinco cifras para realizar una búsqueda."""
    legajo = input("Ingrese el legajo a buscar: ").strip()

    while not legajo.isdigit() or len(legajo) != 5:
        print("Error: el legajo debe tener cinco cifras.")
        legajo = input("Ingrese el legajo a buscar: ").strip()

    return int(legajo)


def cargar_datos(legajos_existentes):
    """Carga los datos de un estudiante y devuelve nombre, género, legajo y notas."""
    print("\n===== CARGA DE ESTUDIANTE =====")

    nombre = validar_nombre()
    genero = validar_genero()
    legajo = validar_legajo(legajos_existentes)

    notas = []
    for j in range(5):
        print("Materia", j + 1)
        nota = validar_nota()
        notas.append(nota)

    print("\nEl estudiante se cargó correctamente.")
    return nombre, genero, legajo, notas


def mostrar_estudiante(nombres, generos, legajos, matriz, indice, promedios=None):
    """Muestra los datos de un estudiante según su posición en las listas."""
    print("\n-----------------------------------")
    print("Nombre:", nombres[indice])
    print("Género:", generos[indice])
    print("Legajo:", legajos[indice])
    print("Calificaciones:", matriz[indice])

    if promedios is not None and len(promedios) == len(nombres):
        print("Promedio:", round(promedios[indice], 2))

    print("-----------------------------------")


def mostrar_todos(nombres, generos, legajos, matriz, promedios=None):
    """Recorre y muestra todos los estudiantes llamando a mostrar_estudiante."""
    for i in range(len(nombres)):
        mostrar_estudiante(nombres, generos, legajos, matriz, i, promedios)


def calcular_promedio(matriz):
    """Calcula y devuelve una lista con el promedio de cada estudiante."""
    promedios = []

    for i in range(len(matriz)):
        suma = 0
        for j in range(len(matriz[i])):
            suma += matriz[i][j]

        promedio = suma / len(matriz[i])
        promedios.append(promedio)

    return promedios


def opcion_promedios(nombres, matriz):
    """Calcula y muestra los promedios de todos los estudiantes."""
    promedios = calcular_promedio(matriz)

    print("\nLos promedios se calcularon correctamente.")
    for i in range(len(promedios)):
        print(nombres[i], "- Promedio:", round(promedios[i], 2))

    return promedios


def ordenar_estudiantes(promedios, orden):
    """Devuelve los índices ordenados por promedio ASC o DESC."""
    indices = []

    for i in range(len(promedios)):
        indices.append(i)

    if orden == "ASC":
        for i in range(len(indices) - 1):
            for j in range(i + 1, len(indices)):
                if promedios[indices[i]] > promedios[indices[j]]:
                    aux = indices[i]
                    indices[i] = indices[j]
                    indices[j] = aux
    else:
        for i in range(len(indices) - 1):
            for j in range(i + 1, len(indices)):
                if promedios[indices[i]] < promedios[indices[j]]:
                    aux = indices[i]
                    indices[i] = indices[j]
                    indices[j] = aux

    return indices


def mostrar_ordenados(nombres, generos, legajos, matriz, promedios, indices):
    """Muestra todos los estudiantes por su indice"""
    for i in range(len(indices)):
        mostrar_estudiante(
            nombres, generos, legajos, matriz, indices[i], promedios
        )


def calcular_promedios_materias(matriz):
    """Calcula y devuelve el promedio general de cada una de las cinco materias."""
    promedios_materias = []

    for columna in range(5):
        suma = 0
        for fila in range(len(matriz)):
            suma += matriz[fila][columna]

        promedios_materias.append(suma / len(matriz))

    return promedios_materias


def mostrar_materia(promedios_materias, indice):
    """Muestra el nombre y el promedio general de una materia."""
    print(
        "MATERIA_" + str(indice + 1),
        "- Promedio general:",
        round(promedios_materias[indice], 2)
    )


def mostrar_todas_materias(promedios_materias):
    """Muestra todas las materias y sus promedios generales."""
    for i in range(len(promedios_materias)):
        mostrar_materia(promedios_materias, i)


def mostrar_materias_mayor_promedio(promedios_materias):
    """Muestra todas las materias que tienen el mayor promedio general."""
    mayor = promedios_materias[0]

    for i in range(1, len(promedios_materias)):
        if promedios_materias[i] > mayor:
            mayor = promedios_materias[i]

    print("Materia/s con mayor promedio general:")
    for i in range(len(promedios_materias)):
        if promedios_materias[i] == mayor:
            mostrar_materia(promedios_materias, i)


def buscar_estudiante(legajos, legajo_buscado):
    """Busca un legajo y devuelve su índice; si no existe, devuelve -1."""
    for i in range(len(legajos)):
        if legajos[i] == legajo_buscado:
            return i

    return -1


def mostrar_estudiante_buscado(nombres, generos, legajos, matriz, promedios, indice):
    """Muestra los datos completos del estudiante encontrado, incluido su promedio."""
    mostrar_estudiante(nombres, generos, legajos, matriz, indice, promedios)


def mostrar_todos_encontrados(nombres, generos, legajos, matriz, promedios, indices):
    """Muestra todos los estudiantes encontrados llamando a la función que muestra uno."""
    for i in range(len(indices)):
        mostrar_estudiante_buscado(
            nombres, generos, legajos, matriz, promedios, indices[i]
        )


def contar_calificaciones(matriz, numero_materia):
    """Cuenta las apariciones de las notas 1 a 10 en la materia indicada."""
    cantidades = [0] * 10
    columna = numero_materia - 1

    for fila in range(len(matriz)):
        nota = matriz[fila][columna]
        cantidades[nota - 1] += 1

    return cantidades


def opcion_cargar(legajos):
    """Ejecuta la carga de un estudiante y devuelve sus datos."""
    return cargar_datos(legajos)


def opcion_mostrar(nombres, generos, legajos, matriz, promedios):
    """Permite mostrar todos los datos o los de un estudiante."""
    print("\n1 - Mostrar todos los estudiantes")
    print("2 - Mostrar un estudiante")
    opcion = input("Seleccione una opción: ").strip()

    match opcion:
        case "1":
            mostrar_todos(nombres, generos, legajos, matriz, promedios)
        case "2":
            legajo = validar_legajo_para_busqueda()
            indice = buscar_estudiante(legajos, legajo)

            if indice == -1:
                print("No se encontró un estudiante con ese legajo.")
            else:
                mostrar_estudiante(
                    nombres, generos, legajos, matriz, indice, promedios
                )
        case _:
            print("Opción incorrecta.")


def opcion_ordenar(nombres, generos, legajos, matriz, promedios):
    """Solicita el sentido de ordenamiento y muestra los estudiantes ordenados."""
    print("\nAscendente (1)")
    print("Descendente (2)")
    opcion = input("Seleccione el orden: ").strip()

    match opcion:
        case "1":
            orden = "ASC"
        case "2":
            orden = "DESC"
        case _:
            print("Opción incorrecta.")
            return

    indices = ordenar_estudiantes(promedios, orden)
    mostrar_ordenados(nombres, generos, legajos, matriz, promedios, indices)


def opcion_materias(matriz):
    """Calcula los promedios de las materias y muestra la/s de mayor promedio."""
    promedios_materias = calcular_promedios_materias(matriz)
    mostrar_materias_mayor_promedio(promedios_materias)


def opcion_buscar(nombres, generos, legajos, matriz, promedios):
    """Busca un estudiante por legajo y muestra sus datos completos."""
    legajo = validar_legajo_para_busqueda()
    indice = buscar_estudiante(legajos, legajo)

    if indice == -1:
        print("No se encontró un estudiante con ese legajo.")
    else:
        mostrar_estudiante_buscado(
            nombres, generos, legajos, matriz, promedios, indice
        )


def opcion_contar_notas(matriz):
    """Muestra cuántas veces aparece cada calificación en una materia."""
    numero_materia = validar_materia()
    cantidades = contar_calificaciones(matriz, numero_materia)

    print("\nFrecuencia de calificaciones de MATERIA_" + str(numero_materia))
    for i in range(len(cantidades)):
        print("Nota", i + 1, ":", cantidades[i], "vez/veces")


def opcion_salir():
    """Muestra el mensaje de finalización del programa."""
    print("\nPrograma finalizado.")


def menu():
    """Controla el menú principal y la ejecución de las opciones del TP."""
    nombres = []
    generos = []
    legajos = []
    matriz = []
    promedios = []
    datos_cargados = False
    opcion = ""

    while opcion != "8":
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1 - Cargar un estudiante")
        print("2 - Mostrar datos")
        print("3 - Calcular promedio de cada estudiante")
        print("4 - Ordenar estudiantes por promedio")
        print("5 - Mostrar materia/s con mayor promedio general")
        print("6 - Buscar estudiante por legajo")
        print("7 - Contar repeticiones de calificaciones")
        print("8 - Salir")
        opcion = input("Ingrese una opción: ").strip()

        if opcion != "1" and not datos_cargados and opcion != "8":
            print("\nPrimero debe cargar al menos un estudiante (opción 1).")
        else:
            match opcion:
                case "1":
                    if len(nombres) >= MAX_ESTUDIANTES:
                        print(
                            f"\nYa se alcanzó el máximo de {MAX_ESTUDIANTES} estudiantes."
                        )
                    else:
                        nombre, genero, legajo, notas = opcion_cargar(legajos)
                        nombres.append(nombre)
                        generos.append(genero)
                        legajos.append(legajo)
                        matriz.append(notas)
                        promedios = []
                        datos_cargados = True
                        print(
                            f"Estudiantes cargados actualmente: {len(nombres)}/{MAX_ESTUDIANTES}"
                        )
                case "2":
                    opcion_mostrar(nombres, generos, legajos, matriz, promedios)
                case "3":
                    promedios = opcion_promedios(nombres, matriz)
                case "4":
                    if promedios == []:
                        print("Primero debe calcular los promedios (opción 3).")
                    else:
                        opcion_ordenar(nombres, generos, legajos, matriz, promedios)
                case "5":
                    opcion_materias(matriz)
                case "6":
                    if promedios == []:
                        print("Primero debe calcular los promedios (opción 3).")
                    else:
                        opcion_buscar(nombres, generos, legajos, matriz, promedios)
                case "7":
                    opcion_contar_notas(matriz)
                case "8":
                    opcion_salir()
                case _:
                    print("Opción incorrecta. Intente nuevamente.")
