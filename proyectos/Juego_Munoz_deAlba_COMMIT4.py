# Nombre del juego: Nerdjo: Sesión en el Dominio del Código
# Integrantes: Kimberly Airam Muñoz de Alba (Código: 222698443)
# Fecha: 27 de noviembre de 2026
# Materia: Programación I (V2213) - Licenciatura en Creatividad Digital (CUGDL)

import random


def mostrar_reglas():
    """Mostrar la historia, reglas, condiciones de victoria/derrota y niveles en consola."""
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
    """Validar que la entrada no esté vacía, sea numérica (.isdigit) y esté en rango."""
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
    """Permitir seleccionar la ruta inicial de estudio antes de iniciar la partida."""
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
    """Dibujar la interfaz estilo Undertale en consola con el estado y el menú de acciones."""
    print("\n" + "=" * 64)
    print(f" TURNO {turno}/{max_turnos} | CONFIANZA: {confianza}/100 | PACIENCIA: {paciencia}/10")
    print(f" FASE ACTUAL: {nivel_actual}")
    print("=" * 64)
    print(f" Nerdjo: \"{dialogo}\"")
    print("-" * 64)
    print(" [1] RESPONDER RETO   [2] TIRAR COQUETEO   [3] REVISAR APUNTES")
    print("=" * 64)


def responder_reto(banco_preguntas, confianza, paciencia):
    """Lanzar una pregunta de programación de la lista y actualiza confianza y paciencia."""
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
    """Aplicar una línea coqueta seleccionada de la lista con resultado aleatorio."""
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
    """Recorrer la matriz 3x3 con ciclos anidados y permite inspeccionar una celda."""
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


def jugar_partida():
    """Ejecutar una partida completa en consola controlando los turnos."""
    confianza = 0
    paciencia = 10
    turno = 1
    max_turnos = 8

    nivel_idx = elegir_nivel()
    etiquetas_nivel = {
        1: "Nivel 1 (2.1 - 2.2)",
        2: "Nivel 2 (3.1 - 3.2)",
        3: "Nivel 3 (4.1 - 4.2)",
        4: "BOSS FINAL: Examen General",
    }
    nivel_actual = etiquetas_nivel[nivel_idx]

    preguntas = [
        {
            "tema": "2.1.4 / 2.2.4",
            "pregunta": "¿Qué devuelve '10' + '5' en Python si no conviertes a int?",
            "opciones": ["15", "'105'", "Error de sintaxis"],
            "correcta": 2,
            "explicacion": "Al ser cadenas (str), '+' concatena y forma '105'.",
        },
        {
            "tema": "3.1.3",
            "pregunta": "Si x = 5, ¿qué evalúa (x > 2) and (x < 4)?",
            "opciones": ["True", "False", "5"],
            "correcta": 2,
            "explicacion": "5 > 2 es True, pero 5 < 4 es False; True and False da False.",
        },
        {
            "tema": "3.2.4",
            "pregunta": "¿Para qué sirve 'break' dentro de un ciclo while?",
            "opciones": ["Salir del ciclo inmediatamente", "Saltar a la siguiente vuelta", "Reiniciar el contador"],
            "correcta": 1,
            "explicacion": "'break' rompe y termina la ejecución del ciclo en ese momento.",
        },
        {
            "tema": "4.1.1 / 4.1.2",
            "pregunta": "¿Por qué conviene pasar variables como parámetros en vez de usar globales?",
            "opciones": ["Porque hace el código más modular y predecible", "Porque Python prohíbe variables", "Para evitar usar 'return'"],
            "correcta": 1,
            "explicacion": "Pasar parámetros evita efectos secundarios ocultos y facilita probar funciones.",
        },
        {
            "tema": "BOSS FINAL (1.1.4 / 3.2.3)",
            "pregunta": "¿Qué estructura permite recorrer una matriz de 3x3 completa?",
            "opciones": ["Un ciclo anidado", "Un condicional if", "Una sola variable"],
            "correcta": 1,
            "explicacion": "Un ciclo anidado recorre cada fila y cada columna de la matriz.",
        },
    ]

    if nivel_idx == 2:
        preguntas = preguntas[1:]
    elif nivel_idx == 3:
        preguntas = preguntas[3:]
    elif nivel_idx == 4:
        preguntas = [preguntas[4], preguntas[3], preguntas[1]]

    coqueteos = [
        {
            "frase": "Oye, ¿eres un bucle infinito? Porque no dejo de pensar en ti.",
            "exito": "Ja... ok, admito que el chiste técnico tuvo gracia.",
            "fallo": "Oye, cálmate, estamos repasando pseudocódigo, no escribiendo novela.",
        },
        {
            "frase": "Con esos lentes pareces más peligroso que un error sin validar.",
            "exito": "Vaya, qué forma tan dramática de decir que te intimido un poco.",
            "fallo": "Eso fue un salto lógico muy forzado... concéntrate.",
        },
        {
            "frase": "¿Y si compilamos nuestro futuro juntos... o primero pasamos este tema?",
            "exito": "Primero pasamos el tema, genio... pero sí, me hiciste reír.",
            "fallo": "Te estás distrayendo demasiado. Siguiente intento.",
        },
    ]

    tablero = [
        ["Apuntes", "Lentes", "Café"],
        ["Diagrama", "NERDJO", "Libreta"],
        ["Código", "Pizarra", "Snacks"],
    ]

    dialogo = "A ver qué tanto sabes de Programación I. Si me impresionas, te sigo el ritmo."

    while turno <= max_turnos:
        if turno >= 6 or nivel_idx == 4:
            nivel_actual = "BOSS FINAL: Examen General"

        mostrar_interfaz(turno, max_turnos, confianza, paciencia, nivel_actual, dialogo)
        accion = pedir_opcion_valida(1, 3, "Elige acción (1-3): ")

        if accion == 1:
            dialogo, confianza, paciencia = responder_reto(preguntas, confianza, paciencia)
        elif accion == 2:
            dialogo, confianza, paciencia = tirar_coqueteo(coqueteos, confianza, paciencia)
        else:
            dialogo, confianza, paciencia = explorar_apuntes(tablero, confianza, paciencia)

        if confianza >= 100:
            confianza = 100
            mostrar_interfaz(turno, max_turnos, confianza, paciencia, nivel_actual, dialogo)
            print("\n*** ¡GANASTE! Nerdjo quedó impresionado con tu lógica y tu estilo. ***")
            return True

        if paciencia <= 0:
            paciencia = 0
            mostrar_interfaz(turno, max_turnos, confianza, paciencia, nivel_actual, dialogo)
            print("\n*** PERDISTE. Nerdjo se cansó de tus errores y coqueteos mal calculados. ***")
            return False

        turno += 1

    print(f"\n*** PERDISTE. Se acabaron los {max_turnos} turnos antes de llegar a 100 de Confianza. ***")
    return False


def main():
    """Función principal que organiza el programa y permite volver a jugar."""
    jugar_de_nuevo = True

    while jugar_de_nuevo:
        mostrar_reglas()
        jugar_partida()

        print("\n¿Quieres volver a jugar?")
        print("  1. Sí, iniciar otra sesión con Nerdjo")
        print("  2. No, salir del juego")
        opcion_final = pedir_opcion_valida(1, 2, "Elige una opción (1-2): ")

        if opcion_final == 2:
            jugar_de_nuevo = False
            print("\nNerdjo: 'Nos vemos en la próxima clase. ¡No olvides hacer tus commits!'")


if __name__ == "__main__":
    main()