inventario = {}

for i in range(3):
    nombre = input(f"Ingresa el nombre del producto {i+1}: ")
    precio = float(input(f"Ingresa el precio de {nombre}: "))
    cantidad = int(input(f"Ingresa la cantidad de {nombre}: "))
    inventario[nombre] = (precio, cantidad)

print("\nProductos en el inventario:")
for producto, datos in inventario.items():
    precio, cantidad = datos
    print(f"{producto}: Precio = {precio}, Cantidad = {cantidad}")

valor_total = sum(precio * cantidad for precio, cantidad in inventario.values())
print(f"\nValor total del inventario: {valor_total}")