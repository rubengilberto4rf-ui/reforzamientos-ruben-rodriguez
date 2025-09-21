"""
Programa que permita sustituir dos departamentos de una lista donde estan seis
"""

# Datos de la lista inicial y su visualización
departamentos = ["Amazonas", "Arequipa", "lambayeque", "La Libertad", "Moquegua", "Piura"]

print (f" lista inicial {departamentos}")



#Ingresar el los dos nuevos departamentos que reemplazaran a los existentes
dep_01 = input ("\n Ingrese el primer departamento: ")
dep_02 = input ("Ingrese el segundo departamento: ")

# Reemplazo segun la condicion de reemplazo (el segundo a posicion 0 y el primero a posicion 1
departamentos[0] =dep_02
departamentos[1] =dep_01

# Mostar lista final con reemplazos realizados
print("\n La lista de departamento se actualizo con exito")
print ("Lista de departamentos")
for i, dep in enumerate (departamentos, start=1):
    print (f"{i} departamento: {dep}")

