print("menu operaciones basicas")
print("1)suma ")
print("2)resta")
print("3)multiplicacion")
print("4)sivision")
a = int(input("ingresa el numero de la opcion que deses: "))
match a:
    case 1:
        a = int(input("ingresa el primer numero: "))
        b = int(input("ingresa el segundo numero: "))
        s = a + b
        print(f"el resultado de la operacion es: {s}")
    case 2:
        a = int(input("ingresa el primer numero: "))
        b = int(input("ingresa el segundo numero: "))
        r = a - b
        print(f"el resultado de la operacion es: {r}")
    case 3:
        a = int(input("ingresa el primer numero: "))
        b = int(input("ingresa el segundo numero: "))
        m = a * b
        print(f"el resultado de la operacion es: {m}")
    case 4:
        a = int(input("ingresa el primer numero: "))
        b = int(input("ingresa el segundo numero: "))
       
        d = a / b
        print(f"el resultado de la operacion es: {d}")
        if(b == 0):print("dato invalido")
    case _: 
        print("opcion invalida")