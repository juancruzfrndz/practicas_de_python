letra=input("ingrese una letra(f o m): ")
while letra != "f" and letra != "m":
    letra=input("ingrese una letra valida (f o m): ")

if letra == "f":
    print("FEMENINO")
else:
    print("MASCULINO")
