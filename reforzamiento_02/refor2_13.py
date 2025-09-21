"""
Programa que convierte dos temperaturas en grados Celsius a Farenheit
"""
# Ingresando la temperatura en Celsius
celsius_1 = float (input("Ingrese la primera temperatura en Celsius a convertir: "))
celsius_2 = float (input("Ingrese la segunda temperatura en Celsius a convertir: "))
# Convirtiendo la temperatura F = °C *9/5 + 32
farenheit_1 = (celsius_1 * 9 ) / 5 + 32
farenheit_2 = (celsius_2 * 9 ) / 5 + 32
# Imprimiendo conversion de temperatura
print (f"La temperatura en °C : {celsius_1}")
print (f"Temperatura en Farenheit : {farenheit_1:.2f}")
print (f"La temperatura en °C : {celsius_2}")
print (f"Temperatura en Farenheit : {farenheit_2:.2f}")
