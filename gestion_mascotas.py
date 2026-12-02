import math  # Solo para math.isfinite: rechaza "nan" e "inf" que float() acepta como números

PESO_MAXIMO_PARA_ADOPCION = 15.0
OPCION_SALIR = 6


# ---------------------------------------------------------------
# FUNCIONES DEL MENÚ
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


def leer_opcion_menu():
    """Lee la opción y retorna un número entre 1 y 6.
    Si el usuario escribe texto o un número fuera de rango, retorna 0
    (0 no es una opción del menú, así el programa principal avisa y vuelve a mostrar el menú)."""
    opcion_texto = input("Elija una opción: ")
    try:
        opcion_elegida = int(opcion_texto)
    except ValueError:
        return 0

    if opcion_elegida < 1 or opcion_elegida > OPCION_SALIR:
        return 0
    return opcion_elegida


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
    return math.isfinite(peso_ingresado) and peso_ingresado > 0


# ---------------------------------------------------------------
# FUNCIONES DE LAS OPCIONES
# ---------------------------------------------------------------
def agregar_mascota(lista_mascotas):
    """Opción 1: pide los datos, los valida y, si todo está bien, agrega la mascota."""
    nombre_ingresado = input("Nombre de la mascota: ")
    if not validar_nombre(nombre_ingresado):
        print("Error: el nombre no puede estar vacío ni ser solo espacios.")
        return

    edad_texto = input("Edad de la mascota (años): ")
    try:
        edad_ingresada = int(edad_texto)
    except ValueError:
        print("Error: la edad debe ser un número entero (sin letras ni decimales).")
        return
    if not validar_edad(edad_ingresada):
        print("Error: la edad debe ser mayor que cero.")
        return

    peso_texto = input("Peso de la mascota (kg): ")
    try:
        peso_ingresado = float(peso_texto)
    except ValueError:
        print("Error: el peso debe ser un número (por ejemplo 8.5).")
        return
    if not validar_peso(peso_ingresado):
        print("Error: el peso debe ser un número mayor que cero.")
        return

    # Todos los datos son válidos: se crea el diccionario y se agrega a la lista.
    mascota_nueva = {
        "nombre": nombre_ingresado.strip(),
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
            nombre_buscado = input("Nombre de la mascota a buscar: ").strip()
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
            nombre_a_eliminar = input("Nombre de la mascota a eliminar: ").strip()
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

        else:
            print("Opción inválida. Ingrese un número del 1 al 6.")


main()
