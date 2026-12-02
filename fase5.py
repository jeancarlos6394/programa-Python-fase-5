#Actividad 5
#jean Carlos Sánchez acosta
#213022A_2204
#Ingenieria en electrónica.

 # Fase 5 - Evaluación Final POA
# Problema 5: Horas trabajadas por semana

# Constantes
LIMITE_HORAS = 40
CANTIDAD_RECURSOS = 4
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]


# Procedimiento auxiliar: pide el nombre y valida que solo tenga letras
def pedir_nombre(numero):
    while True:
        nombre = input("Nombre del recurso " + str(numero) + ": ").strip()
        # replace(" ", "") permite nombres con espacios, ej: "Ana Maria"
        if nombre != "" and nombre.replace(" ", "").isalpha():
            return nombre
        print("Error: el nombre solo puede tener letras y no estar vacío.")


# Procedimiento auxiliar: pide las horas de un día y valida el dato
def pedir_horas(nombre, dia):
    while True:
        try:
            horas = float(input("  Horas de " + nombre + " el " + dia + ": "))
            if horas >= 0:
                return horas
            print("  Error: las horas no pueden ser negativas.")
        except ValueError:
            print("  Error: escriba un número válido.")


# Función 1: suma las horas de un recurso (sin contar el nombre)
def calcular_total_horas(fila):
    total = 0
    # Se empieza en 1 porque la posición 0 es el nombre
    for i in range(1, len(fila)):
        total = total + fila[i]
    return total


# Función 2: clasifica la jornada según el total de horas
def clasificar_jornada(total):
    if total > LIMITE_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"


# Función: crea la matriz pidiendo los datos al usuario
# Formato de cada fila: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
def llenar_matriz():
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


# Procedimiento: recorre la matriz y muestra el reporte final
def mostrar_resultados(matriz):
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