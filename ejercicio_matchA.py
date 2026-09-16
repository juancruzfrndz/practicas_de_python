mes = input("Ingrese un mes: ").lower()

match mes:
    case "enero":
        print("Que comiences bien el año!")
    case "marzo":
        print("A clases!")
    case "julio":
        print("Se vienen las vacaciones!")
    case "diciembre":
        print("Felices fiestas!")
    case _:
        print("No hay un mensaje para ese mes.")