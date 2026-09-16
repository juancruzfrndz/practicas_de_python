numero = int(input("Ingrese un numero primo: "))

cont = 0

if numero < 2:
    print("El numero", numero, "no es primo")

elif numero == 2:
    print("El numero", numero, "es primo")
    cont += 1

else:
    for i in range(2, numero):
        if numero % i == 0:
            cont += 1
            break

    if cont > 0:
        print("El numero", numero, "no es primo")
    else:
        print("El numero", numero, "es primo")