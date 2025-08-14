frutas = []
for i in range(5):
    fruta = input(f"Ingresa la fruta {i+1}: ")
    frutas.append(fruta)

frutas_mayus = [f.upper() for f in frutas]  # Convertir a mayúsculas
frutas_mayus.sort()                         # Ordenar alfabéticamente
print("Frutas en mayúsculas y ordenadas:", frutas_mayus)

with open("frutas.txt", "w") as archivo:
    for f in frutas_mayus:
        archivo.write(f + "\n")

print("La lista de frutas se ha guardado en frutas.txt")