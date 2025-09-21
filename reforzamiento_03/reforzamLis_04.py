"""
Programa que permita eliminar de una lista inicial el nombre de un estudiante
"""

# Crear lista inicial de cinco estudiantes
estudiantes =["Janeth", "Esther", "Raul", "Javier", "Carlos"]
print ("Lista inicial de estudiantes: ")

#Ingresar nombre de estudiante que podria estar en la lista
nombre = input("\nIngrese nombre del estudiante: ")

#Verificando si esta en la lista
if nombre in estudiantes:
    estudiantes.remove(nombre)
    print(f"\nEl estudiante '{nombre}' fue eliminado exitosamente de la lista")
else:
    print(f"\nEl estudiante '{nombre}' fue no se encuentra en la lista")
    estudiantes.append(nombre)

#Mostrar lista actualizada
print ("\nLista actualizada de estudiantes: ")
print(estudiantes)

