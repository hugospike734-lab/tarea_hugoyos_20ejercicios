#cajero automatico
s = 1000
print("1) ver saldo")
print("2) depositar")
print("3) retirar")
a = int(input("ingresa la opcion que desee: "))
match a:
    case 1: 
        print(f"tu saldo es: {s}")
    case 2: 
        h = int(input("ingrese la cantidad que desea depositar: "))
        n = int(input("ingrese el numero de cuenta al que desea depositar:"))
        if h > 1000 :
            print("saldo insuficiente")
        else:
         print(f"se ha depositado: {h} a la cuenta {n}") 
    case 3: 
        r = int(input("ingresa la cantidad que deseas retirar: "))
        if r > 1000: 
            print("saldo insuficiente")
        else:
         print(f"has retirado: {r}")