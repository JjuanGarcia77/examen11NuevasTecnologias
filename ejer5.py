numeros = [12, 45, 67, 23, 89, 34, 56, 78, 10, 90]

print("Todos los números:")
for n in numeros:
    print(n)

print("\nNúmeros mayores que 50:")
for n in numeros:
    if n > 50:
        print(n)

numeros.append(12.5)      
numeros.extend([33.7])    

numeros.insert(2, 100.5)

numeros.remove(numeros[0])  
del numeros[-1]             

print("\nLista final:", numeros)
print("Cantidad de elementos:", len(numeros))