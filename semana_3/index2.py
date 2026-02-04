n1 = int(input("ingresa el Primer numero: "))
n2 = int(input("ingresa el segundo numero: "))
n3 = int(input("ingresa el segundo numero: "))
if (n1 < n2 and n2 > n1 and n1 < n3):
    print(f"el numero mayor es: {n1}")
elif(n2 < n1 and n1 > n2 and n2 < n3):
    print(f"el numero mayor es: {n2}")
elif(n3< n2 and n2 > n3 and n1 > n3):
     print(f"el numero mayor es: {n3}")
else: 
    print("los numeros son iguales")