numeros_tupla = (10, 25, 40, 55, 70, 85)

numeros_lista = list(numeros_tupla)  
numeros_lista.append(99.5)           
numeros_tupla = tuple(numeros_lista) 

valor_pos4 = numeros_tupla[3]        
total_elementos = len(numeros_tupla)

print("Tupla final:", numeros_tupla)
print("Valor en la posición 4:", valor_pos4)
print("Total de elementos:", total_elementos)