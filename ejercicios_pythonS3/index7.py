print("elige una figura")
print("1) cuadrado")
print("2) triangulo")
print("3) rectangulo")
a = int(input("ingrese la opcion que desee: "))
match a:
    case 1:
     c = int(input("ingrese el lado del cuadrado: "))
     l = c * c
     print(f"el area del cuadrado es: {l}")
    case 2:
     j = int(input("ingrese la base del triangulo: "))
     i = int(input("ingrese la altura del triangulo: "))
     t = (j * i) / 2
     print(f"el area del triangulo es: {t}")
    case 3:
     o = float(input("ingrese la base del rectangulo: "))
     v = float(input("ingrese la altura del rectangulo: "))
     m = o * v
     print(f"el area del rectangulo es: {m}")
    case _:
     print("dato invalido")