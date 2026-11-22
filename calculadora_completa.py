def funcion_suma(num1, num2):
    suma = num1 + num2
    return suma

def funcion_resta(num1, num2):
    resta = num1 - num2
    return resta

def funcion_producto(num1, num2):
    producto = num1 * num2
    return producto

def funcion_division(num1, num2):
    if num2 == 0:
        print("error no se puede dividir por 0")
    else:
        division = num1 / num2
        return division

def factorial(numero):
    resultado = 1
    for i in range(1, numero + 1):
        resultado = resultado * i
    return resultado    