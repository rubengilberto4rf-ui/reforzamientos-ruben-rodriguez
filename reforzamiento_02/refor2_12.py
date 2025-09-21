"""
Programa que almacena informacion de un producto comprado
"""
# Ingresando la informacion: nombre, producto, precio unitario, cantidad
nombre = input("Ingrese el nombre: ")
producto = input("Ingrese el producto: ")
precio_unitario = float (input("Ingrese el precio unitario: "))
cantidad = int (input("Ingrese el cantidad: "))
# Calcular el total
total = cantidad * precio_unitario
print (f"\nBuen dia {nombre}, el detalle de su compra es el siguiente: ")
print ("- Producto: ", producto)
print (f"- Precio unitario: {precio_unitario:.2f}")
print ("- Cantidad: ", cantidad)
print (f"- Total: {total:.0f}")
