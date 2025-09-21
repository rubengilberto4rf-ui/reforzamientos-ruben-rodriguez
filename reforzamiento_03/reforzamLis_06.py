"""
Programa que permita reorganizar la lista de invitados
"""

# Definiendo lista de invitados segun orden de llegada a la fiesta
guests = ["Ana", "katherine", "Pedro","Luis", "Raúl", "Fiorella", "Miguel"]
print ("lista inicial de invitados:", guests)

#Creando listas considerando impares y pares
nopares = []
pares = []

#Clasificación el nombre segun su longitud
for g in guests:
    if len(g) % 2 != 0:
        nopares.append(g)
    else:
        pares.append(g)

# ordenando para la salida de las listas
#Ordenando para lista impar
nopares_bien = sorted(nopares, key=lambda x: len(x))

#Ordenando para la lista pares
#reordenando a "Luis"
def clave (nombre):
    if nombre == "Luis":
        return float('inf')
    return len(nombre)
#ordenando lista pares
pares_bien = sorted(pares, key=clave)

#Agrupando listas
lista_suma = nopares_bien + pares_bien

# Imprimiendo resultados
print ("Lista reordenada de invitados:", lista_suma)




