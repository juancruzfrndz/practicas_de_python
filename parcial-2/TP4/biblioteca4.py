import csv
import json
import os

MAX_ESTUDIANTES = 1000


def validar_legajo(legajos):
    """Valida un legajo entero de cinco cifras que no esté repetido."""
    legajo = input("Ingrese legajo (5 cifras): ").strip()
    while not legajo.isdigit() or len(legajo) != 5 or int(legajo) in legajos:
        print("Legajo inválido o repetido.")
        legajo = input("Ingrese legajo (5 cifras): ").strip()
    return int(legajo)


def validar_nombre():
    """Valida que el nombre no esté vacío y contenga letras y espacios."""
    nombre = input("Ingrese nombre y apellido: ").strip()
    while nombre == "" or not nombre.replace(" ", "").isalpha():
        print("Nombre inválido.")
        nombre = input("Ingrese nombre y apellido: ").strip()
    return nombre


def validar_genero():
    """Valida que el género sea F, M o X."""
    genero = input("Ingrese género (F/M/X): ").strip().upper()
    while genero != "F" and genero != "M" and genero != "X":
        print("Género inválido.")
        genero = input("Ingrese género (F/M/X): ").strip().upper()
    return genero


def validar_nota():
    """Valida una nota entera entre 1 y 10."""
    nota = input("Ingrese una nota (1 a 10): ").strip()
    while not nota.isdigit() or int(nota) < 1 or int(nota) > 10:
        print("Nota inválida ")
        nota = input("Ingrese una nota (1 a 10): ").strip()
    return int(nota)


def validar_materia():
    """Valida el número de materia entre 1 y 5."""
    materia = input("Ingrese materia (1 a 5): ").strip()
    while not materia.isdigit() or int(materia) < 1 or int(materia) > 5:
        print("Materia inválida.")
        materia = input("Ingrese materia (1 a 5): ").strip()
    return int(materia)


def validar_legajo_busqueda():
    """Valida un legajo de cinco cifras para una búsqueda."""
    legajo = input("Ingrese legajo a buscar: ").strip()
    while not legajo.isdigit() or len(legajo) != 5:
        print("El legajo debe tener cinco cifras.")
        legajo = input("Ingrese legajo a buscar: ").strip()
    return int(legajo)


def validar_fila_csv(fila, legajos):
    """Valida una fila CSV y devuelve el diccionario o None si hay errores."""
    if len(fila) != 9:
        print("La fila debe contener 9 campos.")
        return None

    legajo_txt = fila[0].strip()
    nombre = fila[1].strip()
    genero = fila[2].strip().upper()

    if not legajo_txt.isdigit() or len(legajo_txt) != 5:
        print("Legajo inválido.")
        return None

    legajo = int(legajo_txt)
    if legajo in legajos:
        print("Legajo repetido.")
        return None

    if nombre == "" or not nombre.replace(" ", "").isalpha():
        print("Nombre inválido.")
        return None

    if genero != "F" and genero != "M" and genero != "X":
        print("Género inválido.")
        return None

    notas = []
    for i in range(3, 8):
        valor = fila[i].strip()
        if not valor.isdigit() or int(valor) < 1 or int(valor) > 10:
            print("Nota inválida.")
            return None
        notas.append(int(valor))

    return {"legajo": legajo, "nombre": nombre, "genero": genero,
            "notas": notas, "promedio": 0}


def cargar_archivo_csv(estudiantes, ruta):
    """Carga y valida los registros de un archivo CSV."""
    legajos = [estud["legajo"] for estud in estudiantes]
    cargados = []

    with open(ruta, "r", newline="") as archivo:
        lector = csv.reader(archivo)
        numero = 1
        primera_fila = True

        for fila in lector:
            if primera_fila:
                primera_fila = False
                continue

            if len(estudiantes) + len(cargados) >= MAX_ESTUDIANTES:
                print("Se alcanzó el máximo de 1000 estudiantes.")
                break

            estudiante = validar_fila_csv(fila, legajos)
            if estudiante is not None:
                cargados.append(estudiante)
                legajos.append(estudiante["legajo"])
            else:
                print("Fila", numero, "omitida.")

            numero += 1

    estudiantes.extend(cargados)
    print("Estudiantes cargados:", len(cargados))


def cargar_estudiante(estudiantes):
    """Carga manualmente un estudiante y lo agrega a la lista."""
    if len(estudiantes) >= MAX_ESTUDIANTES:
        print("Se alcanzó el máximo de 1000 estudiantes.")
        return

    legajos = [estud["legajo"] for estud in estudiantes]
    estudiante = {
        "legajo": validar_legajo(legajos),
        "nombre": validar_nombre(),
        "genero": validar_genero(),
        "notas": [],
        "promedio": 0
    }

    for i in range(5):
        print("Materia", i + 1)
        estudiante["notas"].append(validar_nota())

    estudiantes.append(estudiante)
    print("Estudiante cargado correctamente.")


def normalizar_datos(estudiantes):
    """Convierte nombre y género a mayúscula"""
    normalizados = list(map(
        lambda estud: {**estud, "nombre": estud["nombre"].upper(),"genero": estud["genero"].upper()},estudiantes))
    estudiantes[:] = normalizados
    print("Datos normalizados.")


def calcular_promedios(estudiantes):
    """Calcula los promedios y los guarda en cada diccionario"""
    promedio = lambda notas: sum(notas) / len(notas)
    actualizados = list(map(lambda estud: {**estud, "promedio": promedio(estud["notas"])}, estudiantes))
    estudiantes[:] = actualizados
    print("Promedios calculados.")


def mostrar_estudiante(estudiante):
    """Muestra todos los datos de un estudiante."""
    n = estudiante["notas"]
    print(estudiante["legajo"], "|", estudiante["nombre"], "|",
          estudiante["genero"], "|", n[0], "|", n[1], "|", n[2], "|",
          n[3], "|", n[4], "|", round(estudiante["promedio"], 2))


def mostrar_todos(estudiantes):
    """Muestra el encabezado y todos los estudiantes"""
    print("LEGAJO | NOMBRE | GENERO | N1 | N2 | N3 | N4 | N5 | PROM.")
    for estudiante in estudiantes:
        mostrar_estudiante(estudiante)


def ordenar_estudiantes(estudiantes, orden):
    """Devuelve los estudiantes ordenados por promedio ASC o DESC"""

    ordenados = estudiantes

    if orden == "DESC":
        for i in range(len(ordenados)):
            for j in range(len(ordenados) - 1):
                if ordenados[j]["promedio"] < ordenados[j + 1]["promedio"]:
                    auxiliar = ordenados[j]
                    ordenados[j] = ordenados[j + 1]
                    ordenados[j + 1] = auxiliar

    elif orden == "ASC":
        for i in range(len(ordenados)):
            for j in range(len(ordenados) - 1):
                if ordenados[j]["promedio"] > ordenados[j + 1]["promedio"]:
                    auxiliar = ordenados[j]
                    ordenados[j] = ordenados[j + 1]
                    ordenados[j + 1] = auxiliar

    return ordenados


def opcion_ordenar(estudiantes):
    """Solicita el ordenamiento y muestra los datos ordenados"""
    print("1 - Ascendente")
    print("2 - Descendente")
    opcion = input("Seleccione: ").strip()
    match opcion:
        case "1":
            ordenados = ordenar_estudiantes(estudiantes, "ASC")
        case "2":
            ordenados = ordenar_estudiantes(estudiantes, "DESC")
        case _:
            print("Opción incorrecta.")
            return
    mostrar_todos(ordenados)


def filtrar_promedios_menores_a_cuatro(estudiantes):
    """Filtra los promedios menores a cuatro"""
    filtrados = list(filter(lambda estud: estud["promedio"] < 4, estudiantes))
    if len(filtrados) == 0:
        print("No hay estudiantes con promedio menor a 4.")
    else:
        mostrar_todos(filtrados)


def calcular_promedios_materias(estudiantes):
    """Calcula el promedio general de cada una de las cinco materias."""
    promedios = []
    for materia in range(5):
        suma = 0
        for estudiante in estudiantes:
            suma += estudiante["notas"][materia]
        promedios.append(suma / len(estudiantes))
    return promedios


def mostrar_materia(promedios, indice):
    """Muestra una materia y su promedio general."""
    print("MAT_" + str(indice + 1), "- Promedio general:",
          round(promedios[indice], 2))


def mostrar_materias_mayor_promedio(estudiantes):
    """Muestra todas las materias que tienen el mayor promedio."""
    promedios = calcular_promedios_materias(estudiantes)
    mayor = promedios[0]
    for i in range(1, len(promedios)):
        if promedios[i] > mayor:
            mayor = promedios[i]
    print("Materia/s con mayor promedio general:")
    for i in range(len(promedios)):
        if promedios[i] == mayor:
            mostrar_materia(promedios, i)


def buscar_estudiante(estudiantes, legajo):
    """Busca un legajo y devuelve el índice del estudiante o -1."""
    for i in range(len(estudiantes)):
        if estudiantes[i]["legajo"] == legajo:
            return i
    return -1


def mostrar_estudiante_buscado(estudiantes, legajo):
    """Busca y muestra un estudiante."""
    indice = buscar_estudiante(estudiantes, legajo)
    if indice == -1:
        print("No se encontró un estudiante con ese legajo.")
    else:
        mostrar_estudiante(estudiantes[indice])


def contar_calificaciones(estudiantes, numero_materia):
    """Devuelve una lista de diez posiciones con la frecuencia de cada nota."""
    cantidades = [0] * 10
    columna = numero_materia - 1
    for estudiante in estudiantes:
        nota = estudiante["notas"][columna]
        cantidades[nota - 1] += 1
    return cantidades


def guardar_json(estudiantes, ruta):
    """Guarda la lista de diccionarios en un archivo JSON."""
    with open(ruta, "w") as archivo_json:
        json.dump(estudiantes, archivo_json, indent=4)
    print("Datos guardados en", ruta)


def opcion_cargar_csv(estudiantes):
    """Pide la ruta y ejecuta la carga desde CSV."""
    ruta = input("Ingrese la ruta del archivo CSV: ").strip()

    if os.path.isfile(ruta):
        cargar_archivo_csv(estudiantes, ruta)
    else:
        print("No se encontró el archivo.")


def opcion_cargar_manual(estudiantes):
    """Ejecuta la carga manual de un estudiante."""
    cargar_estudiante(estudiantes)


def opcion_normalizar(estudiantes):
    """Ejecuta la normalización de los datos."""
    normalizar_datos(estudiantes)


def opcion_mostrar(estudiantes):
    """Permite mostrar todos los estudiantes o buscar y mostrar uno."""
    print("1 - Mostrar todos")
    print("2 - Mostrar uno")
    opcion = input("Seleccione: ").strip()
    match opcion:
        case "1":
            mostrar_todos(estudiantes)
        case "2":
            mostrar_estudiante_buscado(estudiantes, validar_legajo_busqueda())
        case _:
            print("Opción incorrecta.")


def opcion_promedios(estudiantes):
    """Ejecuta el cálculo de los promedios."""
    calcular_promedios(estudiantes)


def opcion_filtrar(estudiantes):
    """Ejecuta el filtro de promedios menores a cuatro."""
    filtrar_promedios_menores_a_cuatro(estudiantes)


def opcion_materias(estudiantes):
    """Ejecuta el cálculo y la muestra de las materias con mayor promedio."""
    mostrar_materias_mayor_promedio(estudiantes)


def opcion_buscar(estudiantes):
    """Solicita un legajo y muestra los datos del estudiante."""
    mostrar_estudiante_buscado(estudiantes, validar_legajo_busqueda())


def opcion_contar_notas(estudiantes):
    """Solicita una materia y muestra las frecuencias de sus notas."""
    materia = validar_materia()
    cantidades = contar_calificaciones(estudiantes, materia)
    print("Frecuencia de calificaciones de MAT_" + str(materia))
    for i in range(len(cantidades)):
        print("Nota", i + 1, ":", cantidades[i])


def opcion_guardar_json(estudiantes):
    """Solicita el nombre del archivo y guarda los datos en JSON."""
    ruta = input("Ingrese nombre o ruta del archivo JSON: ").strip()
    if ruta == "":
        print("Debe ingresar un nombre de archivo.")
    else:
        guardar_json(estudiantes, ruta)


def opcion_salir():
    """Muestra el mensaje de salida."""
    print("Programa finalizado.")


def menu():
    """Controla el menú con while y match."""
    estudiantes = []
    promedios_calculados = False
    opcion = ""

    while opcion != "12":
        print("\n========== MENU PRINCIPAL ==========")
        print("1 - Cargar datos desde archivo CSV")
        print("2 - Cargar un estudiante manualmente")
        print("3 - Normalizar datos (mayúsculas)")
        print("4 - Mostrar datos")
        print("5 - Calcular promedios")
        print("6 - Ordenar estudiantes por promedio")
        print("7 - Mostrar estudiantes con promedio menor a 4")
        print("8 - Mostrar materia/s con mayor promedio general")
        print("9 - Buscar estudiante por legajo")
        print("10 - Contar calificaciones de una materia")
        print("11 - Guardar datos en archivo JSON")
        print("12 - Salir")
        opcion = input("Ingrese una opción: ").strip()

        if opcion not in ("1", "2", "12") and len(estudiantes) == 0:
            print("Primero debe cargar los datos (opción 1 o 2).")
        elif opcion in ("6", "7", "9", "11") and not promedios_calculados:
            print("Primero debe calcular los promedios (opción 5).")
        else:
            match opcion:
                case "1":
                    opcion_cargar_csv(estudiantes)
                    promedios_calculados = False
                case "2":
                    opcion_cargar_manual(estudiantes)
                    promedios_calculados = False
                case "3":
                    opcion_normalizar(estudiantes)
                case "4":
                    opcion_mostrar(estudiantes)
                case "5":
                    opcion_promedios(estudiantes)
                    promedios_calculados = True
                case "6":
                    opcion_ordenar(estudiantes)
                case "7":
                    opcion_filtrar(estudiantes)
                case "8":
                    opcion_materias(estudiantes)
                case "9":
                    opcion_buscar(estudiantes)
                case "10":
                    opcion_contar_notas(estudiantes)
                case "11":
                    opcion_guardar_json(estudiantes)
                case "12":
                    opcion_salir()
                case _:
                    print("Opción incorrecta.")
