#tipos de suscripcion
print("ingresa la suscripcion que deseas pagar: ")
print("1) plan basico Q9,2")
print("2) plan estandar Q15,3")
print("3) plan premium Q20")
a = int(input("ingresa la opcion que desees: "))
match a: 
    case 1: 
     print("  la suscripcion basica incluye: ")
     print("1) ACCESO LIMITADO AL CONTENIDO")
     print("2) PUBLICIDAD INCLUIDA")
     print("3) CALIDAD ESTANDAR (SD)")
    case 2:
     print("  la suscripcion estandar incluye: ")
     print("1) ACCESO COMPLETO AL CONTENIDO PRINCIPAL")
     print("2) SIN PUBLICIDAD")
     print("3) MEJOR CALIDAD (HD)")
    case 3:
     print("  la suscripcion premium incluye: ")
     print("1) ACCESO TOTAL A TODO EL CONTENIDO")
     print("2) CONTENIDO EXCLUSIVO, ADELANTADO")
     print("3) MAXIMA CALIDAD (FULL hd / 4k)")
     print("4) SOPORTE VIP O ATENCION DIRECTA")
    case _: 
     print("dato invalido")