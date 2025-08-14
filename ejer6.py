numeros = []
for i in range(5):
    num = float(input(f"Ingresa el número decimal {i+1}: "))
    numeros.append(num)

promedio = sum(numeros) / len(numeros)
mayor = max(numeros)
menor = min(numeros)

print("\nLista ingresada:", numeros)
print(f"Promedio: {promedio}")
print(f"Número mayor: {mayor}")
print(f"Número menor: {menor}")

numeros_ordenados = sorted(numeros)
print("Lista ordenada de menor a mayor:", numeros_ordenados)