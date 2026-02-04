#sentencia de sitch
print("1. azul, 2.amarillo, 3. rojo")
opcion = int(input("ingresa un numero para determinar tu color: "))

match opcion:
    case 1:
        print("has elegido el azul")
    case 2:
         print("has elegido el amarillo")
    case 3: 
           print("has elegido el rojo")
    case _:
          print("opcion invalida")