def clasificar_edad(edad: int) -> str:
    if edad < 0:
        return "Edad inválida"   # Valida que no sea negativa
    elif edad < 12:
        return "Niño"
    elif 12 <= edad <= 17:
        return "Adolescente"
    elif 18 <= edad <= 60:
        return "Adulto"
    else:  # 60 o más
        return "Adulto mayor"

edad_usuario = int(input("Ingresa tu edad: "))
print("Clasificación:", clasificar_edad(edad_usuario))