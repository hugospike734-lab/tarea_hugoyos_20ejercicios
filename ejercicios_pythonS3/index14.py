#conversor de divisas 
a = int(input("ingresa una cantidad (quetzales): "))
print("1) convertir a dolares")
print("2) convertir a euros")
print("3) convertir a libras")
b = int(input("ingresa la opcion que desees: "))
match b: 
    case 1:
     usd = a * 0.13
     print(f"la cantidad en dolares es: {usd} dolares")
    case 2:
     eur = a * 0.12
     print(f"la cantidad en euros es: {eur} euros")
    case 3: 
     gbp = a * 0.10
     print(f"la cantidad en dolares es: {gbp} libras")
    case _:
     print("dato invalido")