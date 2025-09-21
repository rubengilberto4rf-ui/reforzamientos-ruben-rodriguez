"""
Programa que ingresa diez valores a una lista y luego halla la suma y media
"""

# Crear lista
lista_num = []
print ("Debes ingresar exactamente 10 valores numericos")

#Ingresar los 10 valores
for i in range(10):
    valor = float(input (f"Ingresar numero {i+1}: "))
    lista_num.append(valor)
    #Aviso importante cuando se complete
    if i == 9:
        print ("\n se completaron los 10 valores")

# Calcular suma y media de los 10 valores
suma = sum(lista_num)
media = suma/len(lista_num)

# Imprimir resultados
print (">>>>>>>>>>> Resultados <<<<<<<<<<<<<")
print (f"numeros ingresados: {lista_num}")
print (f"suma de numeros: {suma}")
print (f"media de numeros: {media}")

