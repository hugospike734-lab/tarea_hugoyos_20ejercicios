a = int(input("ingrese la cantidad en grados celsius: "))
print("1) celsius")
print("2) farenheits")
b = int(input("ingrese la opcion que desee: "))
match b: 
    case 1: 
        f = (a * 9/5) + 32
        print(f"el resultado de su operacion es: {f} °F")
    case 2:
        k = a + 273.15
        print(f"el resultado de su operacion es: {k} K")
    case _:
        print("dato invalido")