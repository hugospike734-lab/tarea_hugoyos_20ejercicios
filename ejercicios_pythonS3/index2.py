
print("menu de dias de los meses del año")
print("1) enero")
print("2) febrero")
print("3) marzo")
print("4) abril")
print("5) mayo")
print("6) junio")
print("7) julio")
print("8) agosto")
print("9) septiembre")
print("10) octubre")
print("11) noviembre")
print("12) diciembre")
d = int(input("ingresa el numero del mes que deseas ver: "))
match d: 
    case 1: 
        print("enero")
    case 2: 
        print("febrero")
    case 3: 
        print("marzo")
    case 4: 
        print("abril")
    case 5: 
        print("mayo")
    case 6: 
        print("junio")
    case 7: 
        print("julio")
    case 8: 
        print("agosto")
    case 9: 
        print("septiembre")
    case 10: 
        print("octubre")
    case 11: 
        print("noviembre")
    case 12: 
        print("diciembre")
    case _:
        print("dato invalido")