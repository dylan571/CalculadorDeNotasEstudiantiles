print("Bienvenido")


nota1=float(input("Ingrese su nota 1:"))
nota2=float(input("Ingrese su nota 2:"))
nota3=float(input("Ingrese su nota 3:"))
print("La suma de sus notas es:",nota1 + nota2 + nota3)
notaf=float((nota1+nota2+nota3)/3)


print(f"Su promedio es de:{notaf}")
if notaf <6:print("Felicidades, perdiste! XD")
else: print("Felcidades, pasaste!")