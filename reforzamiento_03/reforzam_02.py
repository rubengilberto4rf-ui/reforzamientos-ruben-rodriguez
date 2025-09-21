"""
Programa que Calcula el Indice de Masa Corporal (IMC)
"""

# Datos de entrada (Nombre, peso y altura)
nombre = input ("Ingrese el nombre de la persona: ")
peso = float (input ("Ingrese el peso de la persona (en Kg): "))
altura = float (input ("Ingrese la altura de la persona (en m): "))

# Calculo del Indice de la Masa Corporal (IMC)
imc = peso / (altura ** 2)

# Resultado del IMC

print (f"Estimado(a) {nombre}, tu Indice de Masa Corporal (IMC es: {imc:.2f}")
