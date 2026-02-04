print("menu de dias de la semana")
print("1) primavera")
print("2) verano")
print("3) otoño")
print("4) invierno")
d = int(input("ingresa el numero de la semana que deseas ver: "))
match d: 
    case 1: 
        print("primavera")
    case 2: 
        print("verano")
    case 3: 
        print("otoño")
    case 4: 
        print("invierno")
    case _:
        print("dato invalido")