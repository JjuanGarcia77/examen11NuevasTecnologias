numeros = []

def mostrar_lista():
    if numeros:
        print("Lista actual:", numeros)
    else:
        print("La lista está vacía.")

while True:
    print("\n--- Menú ---")
    print("1. Añadir un número")
    print("2. Insertar un número en una posición específica")
    print("3. Eliminar por valor")
    print("4. Eliminar por índice")
    print("5. Mostrar lista")
    print("6. Salir")

    opcion = input("Selecciona una opción (1-6): ")

    if opcion == "1":
        num = float(input("Ingresa el número a añadir: "))
        numeros.append(num)
        print(f"{num} agregado a la lista.")

    elif opcion == "2":
        num = float(input("Ingresa el número a insertar: "))
        pos = int(input("Ingresa la posición (0-index): "))
        if 0 <= pos <= len(numeros):
            numeros.insert(pos, num)
            print(f"{num} insertado en la posición {pos}.")
        else:
            print("Posición inválida.")

    elif opcion == "3":
        num = float(input("Ingresa el número a eliminar: "))
        if num in numeros:
            numeros.remove(num)
            print(f"{num} eliminado de la lista.")
        else:
            print(f"{num} no se encuentra en la lista.")

    elif opcion == "4":
        pos = int(input("Ingresa el índice del número a eliminar: "))
        if 0 <= pos < len(numeros):
            eliminado = numeros.pop(pos)
            print(f"{eliminado} eliminado de la posición {pos}.")
        else:
            print("Índice inválido.")

    elif opcion == "5":
        mostrar_lista()

    elif opcion == "6":
        print("Saliendo del programa...")
        break

    else:
        print("Opción inválida. Ingresa un número del 1 al 6.")