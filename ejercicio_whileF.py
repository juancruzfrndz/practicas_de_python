numlim=int(input("ingrese la cantidad de numeros que desea ingresar: "))
num=int(input("ingrese un numero: "))
contnum=0
contnum+=num
cont=1
while cont<numlim:
    num=int(input("ingrese un numero: "))
    cont+=1
    contnum+=num

cuenta=contnum/numlim
print("la suma de los numeros es: ",contnum)
print("el promedio de los numeros ingresados es:",cuenta)


