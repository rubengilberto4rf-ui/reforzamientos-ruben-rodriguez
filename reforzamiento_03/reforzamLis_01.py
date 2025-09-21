"""
Programa que permita ingresar tamaño y datos a una lista de nombre de alumnos
"""

# Datos de entrada
# Tamaño de la lista
tamaño = int (input ("Ingresar el numero de alumnos para la lista: "))

# Ingresar nombres en la lista vacia
lista_a = []

print ("\n<<<<<<<Ingreso de nombres >>>>>>>>>>>>")
while len(lista_a) < tamaño:
    nombre = input (f"Ingrese los nombre del alumno {len(lista_a)+1}: ")
    lista_a.append(nombre)
print ("\n Se ha completado la lista de alumnos")

# Dar los resultados de la lista
print ("   Resultados   ")
print (f"tamaño de la lista de alumnos; {len(lista_a)} ")
print ("\n Los nombre de los alumnos ingresados a la lista son: ")
for lista_a in lista_a:
    print (lista_a)


