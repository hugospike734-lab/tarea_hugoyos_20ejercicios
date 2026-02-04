
print("menu de dias de la semana")
print("1) lunes")
print("2) martes")
print("3) miercoles")
print("4) jueves")
print("5) viernes")
print("6) sabado")
print("7) domingo")
d = int(input("ingresa el numero de la semana que deseas ver: "))
match d: 
    case 1: 
        print("Dia lunes")
    case 2: 
        print("Dia martes")
    case 3: 
        print("Dia miercoles")
    case 4: 
        print("Dia jueves")
    case 5: 
        print("Dia viernes")
    case 6: 
        print("Dia sabado")
    case 7: 
        print("Dia domingo")
    case _:
        print("dato invalido")