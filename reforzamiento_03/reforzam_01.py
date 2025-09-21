"""
Programa que convierte soles a dolares
"""
# tipo de cambio ( 1 dolar = 3.51 soles)
tipo_cambio = 3.51

#Cantidades en soles a ser convertidas a dolares
monto_01 = 1350
monto_02 = 845
monto_03 = 600

# Resultados de la conversion a dolares
cambio_1 = monto_01 / tipo_cambio
cambio_2 = monto_02 / tipo_cambio
cambio_3 = monto_03 / tipo_cambio

# Imprimiendo el resultado de conversiones
print (f"S/ {monto_01} soles  = {cambio_1:.2f} dolares")
print (f"S/ {monto_02} soles  = {cambio_2:.2f} dolares")
print (f"S/ {monto_03} soles  = {cambio_3:.2f} dolares")
