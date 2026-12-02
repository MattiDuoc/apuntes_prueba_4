PESO_MAXIMO_PARA_ADOPCION = 15.0
OPCION_SALIR = 6


# ---------------------------------------------------------------
# FUNCIONES DE VALIDACIÓN (solo retornan True/False, no imprimen)
# ---------------------------------------------------------------
def validar_nombre(nombre_ingresado):
    """True si el nombre no está vacío ni es solo espacios."""
    return nombre_ingresado.strip() != ""


def validar_edad(edad_ingresada):
    """True si la edad es un entero mayor que cero."""
    return edad_ingresada > 0


def validar_peso(peso_ingresado):
    """True si el peso es un número finito mayor que cero."""
    return (peso_ingresado) and peso_ingresado > 0


# ---------------------------------------------------------------
# FUNCIONES DE LECTURA
# Cada una repite SOLO su pregunta hasta que el dato sea válido.
# Si hay error, muestra el mensaje y vuelve a pedir el mismo dato
# (no se vuelve al menú).
# ---------------------------------------------------------------
def leer_opcion_menu():
    """Pide la opción hasta que sea un entero entre 1 y 6. Retorna ese número."""
    opcion_valida = False
    opcion_elegida = 0

    while not opcion_valida:
        opcion_texto = input("Elija una opción: ")
        try:
            opcion_elegida = int(opcion_texto)
        except ValueError:
            print(f"Error: '{opcion_texto}' no se puede ingresar como opción. Escriba un número del 1 al 6.")
            continue

        if opcion_elegida < 1 or opcion_elegida > OPCION_SALIR:
            print(f"Error: la opción {opcion_elegida} no existe. Escriba un número del 1 al 6.")
        else:
            opcion_valida = True

    return opcion_elegida


def leer_nombre(pregunta_al_usuario):
    """Pide un nombre hasta que no esté vacío. Retorna el nombre sin espacios sobrantes."""
    nombre_valido = False
    nombre_ingresado = ""

    while not nombre_valido:
        nombre_ingresado = input(pregunta_al_usuario)
        if validar_nombre(nombre_ingresado):
            nombre_valido = True
        else:
            print("Error: el nombre no se puede dejar vacío ni escribir solo espacios.")

    return nombre_ingresado.strip()


def leer_edad():
    """Pide la edad hasta que sea un entero mayor que cero. Retorna la edad."""
    edad_valida = False
    edad_ingresada = 0

    while not edad_valida:
        edad_texto = input("Edad de la mascota (años): ")
        try:
            edad_ingresada = int(edad_texto)
        except ValueError:
            print(f"Error: '{edad_texto}' no se puede ingresar como edad. Debe ser un número entero (sin letras ni decimales).")
            continue

        if validar_edad(edad_ingresada):
            edad_valida = True
        else:
            print(f"Error: la edad {edad_ingresada} no se puede ingresar. Debe ser mayor que cero.")

    return edad_ingresada


def leer_peso():
    """Pide el peso hasta que sea un número mayor que cero. Retorna el peso."""
    peso_valido = False
    peso_ingresado = 0.0

    while not peso_valido:
        peso_texto = input("Peso de la mascota (kg): ")
        try:
            peso_ingresado = float(peso_texto)
        except ValueError:
            print(f"Error: '{peso_texto}' no se puede ingresar como peso. Debe ser un número (por ejemplo 8.5).")
            continue

        if validar_peso(peso_ingresado):
            peso_valido = True
        else:
            print(f"Error: el peso '{peso_texto}' no se puede ingresar. Debe ser un número mayor que cero.")

    return peso_ingresado


# ---------------------------------------------------------------
# FUNCIONES DEL MENÚ Y DE LAS OPCIONES
# ---------------------------------------------------------------
def mostrar_menu():
    """Muestra las opciones en pantalla. No recibe ni retorna nada."""
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar mascota")
    print("2. Buscar mascota")
    print("3. Eliminar mascota")
    print("4. Actualizar estado")
    print("5. Mostrar mascotas")
    print("6. Salir")
    print("=====================================")


def agregar_mascota(lista_mascotas):
    """Opción 1: pide cada dato (repitiendo si hay error) y agrega la mascota."""
    nombre_ingresado = leer_nombre("Nombre de la mascota: ")
    edad_ingresada = leer_edad()
    peso_ingresado = leer_peso()

    mascota_nueva = {
        "nombre": nombre_ingresado,
        "edad": edad_ingresada,
        "peso": peso_ingresado,
        "adoptado": False,  # lo asigna el sistema, no se pide al usuario
    }
    lista_mascotas.append(mascota_nueva)
    print(f"Mascota '{mascota_nueva['nombre']}' registrada correctamente.")


def buscar_mascota(lista_mascotas, nombre_buscado):
    """Retorna la posición de la mascota con ese nombre exacto (distingue mayúsculas),
    o -1 si no existe."""
    for posicion_actual in range(len(lista_mascotas)):
        if lista_mascotas[posicion_actual]["nombre"] == nombre_buscado:
            return posicion_actual
    return -1


def actualizar_estado(lista_mascotas):
    """Opción 4: peso <= 15.0 -> adoptado True; si es mayor -> False. Aplica a todos."""
    for mascota_actual in lista_mascotas:
        mascota_actual["adoptado"] = mascota_actual["peso"] <= PESO_MAXIMO_PARA_ADOPCION


def mostrar_mascotas(lista_mascotas):
    """Opción 5: actualiza el estado de todas y luego las muestra."""
    actualizar_estado(lista_mascotas)

    print("\n=== LISTA DE MASCOTAS ===")
    if len(lista_mascotas) == 0:
        print("No hay mascotas registradas.")
        return

    for mascota_actual in lista_mascotas:
        if mascota_actual["adoptado"]:
            estado_texto = "ADOPTADO"
        else:
            estado_texto = "EN ADOPCION"

        print(f"\nNombre: {mascota_actual['nombre']}")
        print(f"Edad: {mascota_actual['edad']}")
        print(f"Peso: {mascota_actual['peso']}")
        print(f"Estado: {estado_texto}")
        print("********************************************")


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------
def main():
    lista_mascotas = []  # la colección existe desde el inicio y parte vacía
    opcion_elegida = 0   # valor inicial distinto de 6 para que el ciclo parta

    while opcion_elegida != OPCION_SALIR:
        mostrar_menu()
        opcion_elegida = leer_opcion_menu()

        if opcion_elegida == 1:
            agregar_mascota(lista_mascotas)

        elif opcion_elegida == 2:
            nombre_buscado = leer_nombre("Nombre de la mascota a buscar: ")
            posicion_encontrada = buscar_mascota(lista_mascotas, nombre_buscado)
            if posicion_encontrada != -1:
                mascota_encontrada = lista_mascotas[posicion_encontrada]
                print(f"Mascota encontrada en la posición {posicion_encontrada}:")
                print(f"Nombre: {mascota_encontrada['nombre']}")
                print(f"Edad: {mascota_encontrada['edad']}")
                print(f"Peso: {mascota_encontrada['peso']}")
                if mascota_encontrada["adoptado"]:
                    print("Estado: ADOPTADO")
                else:
                    print("Estado: EN ADOPCION")
            else:
                print(f"La mascota '{nombre_buscado}' no se encuentra registrada.")

        elif opcion_elegida == 3:
            nombre_a_eliminar = leer_nombre("Nombre de la mascota a eliminar: ")
            posicion_encontrada = buscar_mascota(lista_mascotas, nombre_a_eliminar)
            if posicion_encontrada != -1:
                mascota_a_eliminar = lista_mascotas[posicion_encontrada]
                lista_mascotas.remove(mascota_a_eliminar)
                print(f"La mascota '{nombre_a_eliminar}' fue eliminada.")
            else:
                print(f"La mascota '{nombre_a_eliminar}' no se encuentra registrada.")

        elif opcion_elegida == 4:
            actualizar_estado(lista_mascotas)
            print("Estado de todas las mascotas actualizado.")

        elif opcion_elegida == 5:
            mostrar_mascotas(lista_mascotas)

        elif opcion_elegida == OPCION_SALIR:
            print("Gracias por usar el sistema. Vuelva Pronto")


main()