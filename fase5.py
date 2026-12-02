#Actividad 5
#jean Carlos Sánchez acosta
#213022A_2204
#Ingenieria en electrónica.
#Fase 5 - Evaluación Final POA
#Problema 5: Horas trabajadas por semana

# Constantes
LIMITE_HORAS = 40
CANTIDAD_RECURSOS = 4
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]


def pedir_nombre(numero):
    """Pide el nombre de un recurso y valida que solo tenga letras.

    Parámetros:
        numero (int): posición del recurso (1 a 4), solo para el mensaje.

    Retorna:
        str: nombre válido del recurso.
    """
    while True:
        nombre = input("Nombre del recurso " + str(numero) + ": ").strip()
        # replace(" ", "") permite nombres con espacios, ej: "Ana Maria"
        if nombre != "" and nombre.replace(" ", "").isalpha():
            return nombre
        print("Error: el nombre solo puede tener letras y no estar vacío.")


def pedir_horas(nombre, dia):
    """Pide las horas trabajadas en un día y valida el dato.

    Parámetros:
        nombre (str): nombre del recurso, solo para el mensaje.
        dia (str): día de la semana que se está registrando.

    Retorna:
        float: horas trabajadas, un número mayor o igual a 0.
    """
    while True:
        try:
            horas = float(input("  Horas de " + nombre + " el " + dia + ": "))
            if horas >= 0:
                return horas
            print("  Error: las horas no pueden ser negativas.")
        except ValueError:
            print("  Error: escriba un número válido.")


def calcular_total_horas(fila):
    """Suma las horas semanales de un recurso.

    Parámetros:
        fila (list): [nombre, lunes, martes, miércoles, jueves, viernes].

    Retorna:
        float: total de horas de la semana (sin contar el nombre).
    """
    total = 0
    # Se empieza en 1 porque la posición 0 es el nombre
    for i in range(1, len(fila)):
        total = total + fila[i]
    return total


def clasificar_jornada(total):
    """Clasifica la jornada laboral según el total de horas.

    Parámetros:
        total (float): total de horas semanales del recurso.

    Retorna:
        str: "Sobretiempo" si el total es mayor a 40,
             "Horario estándar" en caso contrario.
    """
    if total > LIMITE_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def llenar_matriz():
    """Crea la matriz pidiendo los datos de los 4 recursos al usuario.

    Al terminar la semana de cada recurso muestra su total y su clasificación.

    Parámetros:
        Ninguno.

    Retorna:
        list: matriz con una fila por recurso, con el formato
              [nombre, lunes, martes, miércoles, jueves, viernes].
    """
    matriz = []
    for r in range(CANTIDAD_RECURSOS):
        nombre = pedir_nombre(r + 1)
        fila = [nombre]
        for dia in DIAS:
            horas = pedir_horas(nombre, dia)
            fila.append(horas)
        matriz.append(fila)

        # Apenas termina la semana de este recurso, se calcula su total
        total = calcular_total_horas(fila)
        clasificacion = clasificar_jornada(total)
        print(">> Semana de", nombre, "terminada. Total:", total,
              "horas -", clasificacion)
        print()
    return matriz


def mostrar_resultados(matriz):
    """Muestra el reporte final con nombre, total y clasificación.

    Parámetros:
        matriz (list): matriz con las horas de todos los recursos.

    Retorna:
        None: solo imprime en pantalla.
    """
    print("REPORTE DE HORAS SEMANALES")
    print("-" * 50)
    for fila in matriz:
        nombre = fila[0]
        total = calcular_total_horas(fila)
        clasificacion = clasificar_jornada(total)
        print("Recurso:", nombre)
        print("Total de horas:", total)
        print("Clasificación:", clasificacion)
        print("-" * 50)


# Programa principal
print("REGISTRO DE HORAS TRABAJADAS")
print()
matriz = llenar_matriz()
mostrar_resultados(matriz)
