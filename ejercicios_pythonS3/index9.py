#paridad y signo
a = int(input("ingresa un numero: "))
print("1) verificar si es par")
print("2) verifivar si es positivo / negativo")
b = int(input("ingrese la opcion que desee: "))
match b: 
    case 1:
     if a % 2 == 0:
      print("El numero es par")
     else: 
      print("el numero es impar")
    case 2:
     if a >0:
        print("el numero es positivo")
     else: 
        print("el numero es negativo")
    case _:
        print("dato invalido")
    