#piedra papel o tijera
c = 2
print("1) piedra")
print("1) papel")
print("1) tijera")
a = int(input("ingresa la opcion que deses: "))
match a:
    case 1:
     print("papel")
     print("has elegido piedra")
     print("has perdido!")
    case 2:
     print("papel")
     print("has elegido papel")
     print("empate!")
    case 3:
     print("papel")
     print("has elegido tijera")
     print("has GANADO!")
    case _:
     print("dato invalido")