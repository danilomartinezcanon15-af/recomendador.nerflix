while True:

    nombre = input("Ingrese su nombre: ")

    print("\n¿Qué desea?")
    print("1. Recomendación de película")
    print("2. Recomendación de producto")

    opcion = input("Seleccione una opción (1 o 2): ")

    # ===== PELÍCULAS =====
    if opcion == "1":

        genero = input("\nIngrese su género favorito: ")

        if genero == "Acción":
            recomendacion = "Misión Imposible"

        elif genero == "Comedia":
            recomendacion = "Son como niños"

        elif genero == "Drama":
            recomendacion = "En busca de la felicidad"

        elif genero == "Ciencia Ficción":
            recomendacion = "Interestelar"

        elif genero == "Terror":
            recomendacion = "El conjuro"

        else:
            # NUEVA REGLA: popular si no hay datos
            recomendacion = "Avatar (película popular)"

        print("\nHola", nombre + ", te recomendamos:", recomendacion)

    # ===== PRODUCTOS =====
    elif opcion == "2":

        producto = input("\nIngrese el producto que compró: ")

        if producto == "Celular":
            recomendacion = "Audífonos"

        elif producto == "Portátil":
            recomendacion = "Mouse"

        elif producto == "Televisor":
            recomendacion = "Barra de sonido"

        elif producto == "Libro":
            recomendacion = "Lámpara de lectura"

        elif producto == "Consola":
            recomendacion = "Control adicional"

        else:
            # NUEVA REGLA: producto popular
            recomendacion = "Tarjeta regalo (producto popular)"

        print("\nHola", nombre + ", también podrías comprar:", recomendacion)

    else:
        print("Opción no válida")

    continuar = input("\n¿Desea atender a otro usuario? (si/no): ")

    if continuar.lower() != "si":
        print("\nGracias por usar el sistema")
        break