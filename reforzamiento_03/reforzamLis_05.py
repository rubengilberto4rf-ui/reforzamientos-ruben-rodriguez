"""
Programa que permita ingresar nombres de empresas relacionadas con el mundo TI
"""

# Definir tamaño de lista
tamano = int (input ("Ingrese el tamaño de la lista > o= 5"))

#Ingresar los nombres a lista
companias = []
print ("\nIngrese los nombre de las compañias relacionadas con TI segun el tamaño")
for i in range(tamano):
    nombre = input (f"Ingrese el nombre de la compania {i+1}: ")
    companias.append(nombre)

#Haciendo copia con nombres de companias repetidas
companias_repetidas = companias.copy()
print ("\nIngresar companias adicionales (algunas podrian ser repetidas): ")
adicionales = int(input("Indique cuantos adicionales ingresara: "))

for i in range(adicionales):
    nombre_adicional =input (f"Ingrese el nombre de la compañia adicional {i+1}: ")
    companias_repetidas.append(nombre_adicional)
# Eliminando duplicdos en la lista
companias_solas = list(set(companias_repetidas))

#Mostrando resultados
print ("\n <<<<<<<<<<<<<< Resultados >>>>>>>>>>>")
print (f"Lista inicia: {companias}")
print (f"Lista con repetidas: {companias_repetidas}")
print (f"Lista sin repetidas: {companias_solas}")



