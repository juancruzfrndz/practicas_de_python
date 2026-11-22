def crear_lista(elementos: int) -> list:
    lista = [0] * elementos
    
    return lista
    

def poblar_lista(numero: int):
    acum = 1
    lista = crear_lista(5)
    
    for i in range(len(lista)):
        lista[i] = int(input("Ingrese un numero: "))
        acum *= lista[i]
        
    return lista, acum
    

mi_lista, acum = poblar_lista(5)

for elemento in mi_lista:
    print(elemento)

print("el promedio de la lista es", acum)