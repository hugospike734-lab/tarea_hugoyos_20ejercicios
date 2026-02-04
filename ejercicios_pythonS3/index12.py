#sistema de notas
print("rango: (1-10) ")
a = int(input("ingrese su nota escolar: "))
if a > 0 and a < 5:
    print("insuficinete")
elif a > 4 and a < 7:
    print("suficiente")
elif a > 6 and a < 9 :
    print("notable")
elif a > 8 and a < 11:
    print("sobre saliente")
else:
    print("dato invalido")