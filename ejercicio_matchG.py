print("operaciones:\nsumar\nrestar\nmultiplicar\ndividir")
num1 = int(input("ingrese un numero: "))
num2 = int(input("ingrese otro numero: "))
operacion = input("seleccione que operacion desea realizar(sumar, restar, multiplicar o dividir): ")
match operacion:
    case "sumar":
        suma = num1 + num2
        print("la suma es: ", suma)
    case "restar":
        resta = num1 - num2
        print("la resta es: ", resta)
    case "multiplicar":
        multiplo = num1 * num2
        print("la multiplicacion da: ", multiplo)
    case "dividir":
        if num2 == 0:
            print("error al dividir por 0")
        else:
            division = num1 / num2
            division = round(division, 2)
            print("la division es: ", division)
    case _:
        print("error operacion no valida")

