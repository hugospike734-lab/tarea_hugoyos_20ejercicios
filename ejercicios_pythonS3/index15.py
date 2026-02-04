#calculo de impuestos
a = int(input("ingresa tu salario: "))
print("1) publico")
print("2) privado")
print("3) independiente")
b = int(input("ingresa el tipo de empleado que eres: "))
match b: 
    case 1: 
     s1= a * 0.08
     print(f"el impuesto de tu salario es: {s1}")
    case 2:
     s2= a * 0.10
     print(f"el impuesto de tu salario es: {s2}")
    case 3:
     s3= a * 0.15
     print(f"el impuesto de tu salario es: {s3}")
    case _:
     print("dato invalido")