#calculadora de potencia / raiz
a = int(input("ingresa un numero: "))
print("1) elevar al cuadrado")
print("2) raiz cuadrada")
b = int(input("ingrese la opcion que desee: "))
match b: 
    case 1:
        i = a * a
        print(f"el cuadrado del numero es: {i}")
    case 2: 
        import math 
        l = math.sqrt(a)
        print(f"la raiz dle numero es: {l}")
    case _: 
        print("dato invalido")
