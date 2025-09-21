"""
Programa que convierte flotantes en enteros y verifica si residuos es cero
"""

# Datos de entrada (dos numeros flotantes)
numero_1 = float (input ("Ingrese el primer numero flotante: "))
numero_2 = float (input ("Ingrese el segundo numero flotante: "))

#Conversion a numeros enteros
numero_1 = int(numero_1)
numero_2 = int(numero_2)

# Verificacion si es el 1er numero es multiplo del 2do numero y si Mod deja residuo
# Condicion para que realice el calculo
if numero_2 != 0:
    if numero_1 % numero_2 == 0:
        print (f"El primer numero {numero_1} es multiplo del segundo numero {numero_2}.")
    else:
        print (f"El primer numero: {numero_1} no es multiplo del segundo numero: {numero_2}.")
else:
    print ("por ser el segundo numero igual a cero no puede dar resultado")
