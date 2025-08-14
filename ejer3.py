numeros_str = input("Ingresa 4 números separados por comas: ")

numeros_lista = [float(n.strip()) for n in numeros_str.split(",")]
numeros_tupla = tuple(numeros_lista)

promedio = sum(numeros_tupla) / len(numeros_tupla)
maximo = max(numeros_tupla)
minimo = min(numeros_tupla)

print("Tupla de números:", numeros_tupla)
print("Promedio:", promedio)
print("Máximo:", maximo)
print("Mínimo:", minimo)