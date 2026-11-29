# Nombre del juego: Nerdjo: Sesión en el Dominio del Código
# Integrantes: Kimberly Airam Muñoz de Alba (Código: 222698443)
# Fecha: 20 de noviembre de 2026
# Materia: Programación I (V2213) - Licenciatura en Creatividad Digital (CUGDL)

import random


def mostrar_reglas():
    print("=" * 64)
    print("NERDJO: SESIÓN EN EL DOMINIO DEL CÓDIGO")
    print("=" * 64)
    print("Estás encerrada estudiando con Satoru Gojo en versión tutor nerd.")
    print("Cada acierto sube su CONFIANZA; cada error o coqueteo mal")
    print("calculado baja su PACIENCIA y lo espanta.\n")
    print("REGLAS:")
    print("- Empiezas con 0 de Confianza y 10 de Paciencia.")
    print("- GANAS al llegar a 100 de Confianza (y superar el Boss Final).")
    print("- PIERDES si la Paciencia llega a 0 o se acaban los 8 turnos.")
    print("=" * 64)


def pedir_opcion_valida(minimo, maximo, mensaje):
    while True:
        entrada = input(mensaje).strip()
        if entrada == "":
            print("  [!] Nerdjo: '¿Y el silencio? Escribe algo, por favor.'")
            continue
        if not entrada.isdigit():
            print("  [!] Nerdjo: 'Eso no es un entero válido. Intenta con números.'")
            continue
        valor = int(entrada)
        if valor < minimo or valor > maximo:
            print(f"  [!] Elige un número entre {minimo} y {maximo}.")
            continue
        return valor


def elegir_nivel():
    niveles = [
        "Nivel 1: Tipos de datos, operadores y E/S (2.1 - 2.2)",
        "Nivel 2: Selección y Ciclos (3.1 - 3.2)",
        "Nivel 3: Funciones y Calidad/Git (4.1 - 4.2)",
        "Modo directo al Boss Final: Examen General",
    ]
    print("\n--- SELECCIONA TU RUTA DE ESTUDIO ---")
    for i in range(len(niveles)):
        print(f"  {i + 1}. {niveles[i]}")
    return pedir_opcion_valida(1, len(niveles), "Elige una opción (1-4): ")


def mostrar_interfaz(turno, max_turnos, confianza, paciencia, nivel_actual, dialogo):
    print("\n" + "=" * 64)
    print(f" TURNO {turno}/{max_turnos} | CONFIANZA: {confianza}/100 | PACIENCIA: {paciencia}/10")
    print(f" FASE ACTUAL: {nivel_actual}")
    print("=" * 64)
    print(f" Nerdjo: \"{dialogo}\"")
    print("-" * 64)
    print(" [1] RESPONDER RETO   [2] TIRAR COQUETEO   [3] REVISAR APUNTES")
    print("=" * 64)


def responder_reto(banco_preguntas, confianza, paciencia):
    if len(banco_preguntas) == 0:
        return (
            "Nerdjo: '¡Ya cubrimos todas las preguntas de esta tanda!' (+15 Confianza)",
            confianza + 15,
            paciencia,
        )

    pregunta_data = banco_preguntas.pop(0)
    print(f"\n[Tema {pregunta_data['tema']}] {pregunta_data['pregunta']}")
    for i in range(len(pregunta_data["opciones"])):
        print(f"  {i + 1}. {pregunta_data['opciones'][i]}")

    eleccion = pedir_opcion_valida(1, len(pregunta_data["opciones"]), "Tu respuesta: ")
    if eleccion == pregunta_data["correcta"]:
        return (
            f"Nerdjo: '¡Exacto! {pregunta_data['explicacion']}' (+25 Confianza)",
            confianza + 25,
            paciencia,
        )
    else:
        return (
            f"Nerdjo: 'Mm... no. {pregunta_data['explicacion']}' (-2 Paciencia)",
            max(0, confianza - 5),
            paciencia - 2,
        )


def tirar_coqueteo(coqueteos, confianza, paciencia):
    print("\n--- ELIGE TU LÍNEA COQUETA ---")
    for i in range(len(coqueteos)):
        print(f"  {i + 1}. \"{coqueteos[i]['frase']}\"")

    idx = pedir_opcion_valida(1, len(coqueteos), "Elige (1-3): ") - 1
    linea = coqueteos[idx]
    efecto_positivo = random.choice([True, False])

    if efecto_positivo:
        return (
            f"Nerdjo (se ajusta los lentes, un poco sorprendido): '{linea['exito']}' (+20 Confianza)",
            confianza + 20,
            paciencia,
        )
    else:
        return (
            f"Nerdjo (se congela y retrocede): '{linea['fallo']}' (-3 Paciencia)",
            max(0, confianza - 10),
            paciencia - 3,
        )


def explorar_apuntes(tablero, confianza, paciencia):
    print("\n--- ESCRITORIO Y APUNTES DE NERDJO (3x3) ---")
    for fila in range(len(tablero)):
        renglon = ""
        for col in range(len(tablero[fila])):
            renglon += f"[{tablero[fila][col]:^11}] "
        print(f"Fila {fila + 1}: {renglon}")

    f = pedir_opcion_valida(1, 3, "Fila a revisar (1-3): ") - 1
    c = pedir_opcion_valida(1, 3, "Columna a revisar (1-3): ") - 1

    zona = tablero[f][c]
    if zona == "Revisado":
        return (
            "Nerdjo: 'Ya revisaste esa parte de mi escritorio, ¿buscas algo más?' (-1 Paciencia)",
            confianza,
            paciencia - 1,
        )

    tablero[f][c] = "Revisado"
    if zona == "Lentes":
        return (
            "Nerdjo: '¡Oye, no toques mis lentes! Aunque... se ve que te fijas en detalles.' (+15 Confianza, -1 Paciencia)",
            confianza + 15,
            paciencia - 1,
        )
    elif zona == "NERDJO":
        return (
            "Nerdjo: '¿Qué? ¿Tengo un error de sintaxis en la cara?' (+15 Confianza)",
            confianza + 15,
            paciencia,
        )
    else:
        return (
            f"Revisas '{zona}' y encuentras un apunte útil para repasar. (+10 Confianza)",
            confianza + 10,
            paciencia,
        )