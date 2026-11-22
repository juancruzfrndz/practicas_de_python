num=int(input("ingrese el numero que desea factorear: "))
cont=0
acum=1
respuesta=+ num
while cont!=num:
    acum=num*acum
    num=num-1

print("el factorial de ", respuesta ,"es",acum)