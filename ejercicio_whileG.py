numlim = int(input("ingrese la cantidad de numeros que desea ingresar: "))
contnum= 0
contnegav= 0
cont = 0
while cont<numlim:
    num = int(input("ingrese un numero: "))
    if num > 0:
        contnum += num
    else:
        if contnegav == 0:
            contnegav += num
        else:
            contnegav *= num
    cont+=1



cuenta=contnum/numlim
print("la suma de los numeros es: ",contnum)
print("los numeros negativos multiplicados dan como resultado", contnegav)


