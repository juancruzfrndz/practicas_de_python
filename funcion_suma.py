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
    division = num1 / num2
    return division


num1=int(input("ingrese un numero entero: "))
num2=int(input("ingrese un numero entero: "))
print(funcion_suma(num1, num2))
print(funcion_resta(num1, num2))
print(funcion_producto(num1, num2))
print(funcion_division(num1, num2))