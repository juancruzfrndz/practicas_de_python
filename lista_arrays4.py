def crear_lista(elementos: int) -> list:
    lista = [0] * elementos
    
    return lista
    

def poblar_lista(numero: int):
    acum = 0
    cont=0
    lista = crear_lista(5)
    
    for i in range(len(lista)):
        lista[i] = int(input("Ingrese un numero: "))
        if lista[i] >=0:
            acum += lista[i]
            cont += 1
        
    return lista, acum, cont
    

mi_lista, acum, cont= poblar_lista(5)

for elemento in mi_lista:
    print(elemento)

cuenta = acum / cont
print("el promedio de la lista es", cuenta)