"""dinero = float(input("Ingerese la cantidad a ahorrar: "))
ahorro = 0
while ahorro != dinero:
    cantidad = int(input("Ingrese la cantidad a depositar: "))
    ahorro+=cantidad
    if ahorro>=dinero:
        print("usted a alcanzado el objtivo de: ", dinero)
    else:
        print("Usted tiene un ahorro de: ",ahorro)"""


"""numero = int(input("Ingrse un numero(mayor o igual que 42): "))
while numero < 42:
    print ("El numero ingresado es menor que 42")
    numero=int(input("Ingrese un numero(mayor o igual que 42): "))
print ("Usted ha ingresado un numero mayor-igual que 42 >= ",numero)"""


"""import random
numero_secreto = int(random.randint(1 , 100))
num = int(input("Ingrese un numero: "))
while num!=numero_secreto:
    if num > numero_secreto:
        print("El numero es menor")
        num = int(input("Ingrese otro numero: "))
    elif num < numero_secreto:
        print("El numero es mayor")
        num = int(input("Ingrese otro numero: "))
print("Numero correcto!: ",num)"""

numero = int(input("Ingrese un numero: "))
while numero<0 or numero>11:
    print("ERROR, ingrese un numero entre 1 y 10")
    numero = int(input("Ingrese un numero: "))
print("Usted ha ingresado: ",numero)