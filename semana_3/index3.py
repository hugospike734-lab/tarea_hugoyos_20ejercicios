n1 = int(input("ingresa el Primer numero: "))
n2 = int(input("ingresa el segundo numero: "))
n3 = int(input("ingresa el segundo numero: "))
if (n1 == n2 ):
    print(f"estos numeros son iguales: {n1},{n2}")
elif(n1 == n3 ):
    print(f"estos numeros son iguales: {n1},{n3}")
elif(n2 == n1 ):
    print(f"estos numeros son iguales: {n2},{n1}")
elif(n2 == n3 ):
    print(f"estos numeros son iguales: {n2},{n3}")
elif(n3 == n1 ):
    print(f"estos numeros son iguales: {n3},{n1}")
elif(n3 == n2 ):
    print(f"estos numeros son iguales: {n3},{n2}")
else: 
    print("los numeros son iguales")