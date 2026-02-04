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
d = int(input("ingresa la opcion que desees: "))
match d: 
    case 1: 
        print("enero tiene 31 dias")
    case 2: 
        print("febrero tiene 28 dias")
    case 3: 
        print("marzo tiene 31 dias")
    case 4: 
        print("abril abril tiene 30 dias")
    case 5: 
        print("mayo tiene 31 dias")
    case 6: 
        print("junio tiene 30 dias")
    case 7: 
        print("julio tiene 31 dias")
    case 8: 
        print("agosto 31 dias")
    case 9: 
        print("septiembre tiene 30 dias")
    case 10: 
        print("octubre tiene 31 dias")
    case 11: 
        print("noviembre tiene 30 dias")
    case 12: 
        print("diciembre tiene 31 dias")
    case _:
        print("dato invalido")