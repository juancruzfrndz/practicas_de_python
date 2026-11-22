acum = 0
def crear_lista(elementos : int)->list:
    lista = [0] * elementos
    
    return lista
    
def poblar_lista(numero:int):
    lista = crear_lista(5)
    for i in range(len(lista)):
        lista[i] = int(input("ingrse un numero: "))
        acum += lista[i]
        
    return lista
        
mi_lista = poblar_lista(5)

for elemento in mi_lista:
    print(elemento)
    cuenta=acum/5
    print(cuenta)
