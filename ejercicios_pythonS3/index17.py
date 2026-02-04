#direcciones de brujula
print("1) 0")
print("2) 90")
print("3) 180")
print("4) 270")
a = int(input("ingresa un angulo: "))
match a: 
    case 1:
     a = 0
     if a == 0:
      print("norte")
    case 2: 
     a = 90
     if a == 90:
      print("este")
    case 3: 
      a = 180
      if a == 180:
       print("sur")
    case 4: 
      a = 270
      if a == 270:
       print("oese")
    case _:
     print("dato invalido")
