# Nombre del juego: Nerdjo: Sesión en el Dominio del Código
# Integrantes: Kimberly Airam Muñoz de Alba (Código: 222698443)
# Fecha: 29 de noviembre de 2026
# Materia: Programación I (V2213) - Licenciatura en Creatividad Digital (CUGDL)

import random
import turtle


def configurar_ventana_turtle():
    """Iniciary configurar la ventana gráfica opcional de Turtle para el pixel art."""
    try:
        pantalla = turtle.Screen()
        pantalla.title("Nerdjo: Dominio del Código (Pixel Art - Turtle)")
        pantalla.bgcolor("#090814")
        pantalla.setup(width=460, height=540)
        pantalla.tracer(0)

        lapiz = turtle.Turtle()
        lapiz.hideturtle()
        lapiz.speed(0)
        lapiz.penup()
        return pantalla, lapiz
    except Exception:
        return None, None


def dibujar_nerdjo_turtle(pantalla, lapiz, mood, turno, max_turnos, confianza, paciencia):
    """Dibujar el retrato pixel art 32x32 de Gojo nerd y el marcador en Turtle."""
    if pantalla is None or lapiz is None:
        return

    try:
        lapiz.clear()

        paleta = {
            ".": None,
            "K": "#090812",  # Contorno oscuro
            "W": "#FFFFFF",  # Blanco puro (brillo cabello/ojos)
            "H": "#E2ECFF",  # Cabello blanco platino base
            "S": "#B8C9EB",  # Sombra cabello blanco
            "F": "#FFE0CC",  # Piel clara
            "E": "#F2BFA0",  # Sombra piel
            "B": "#FF7597",  # Rubor / Sonrojo
            "C": "#00F0FF",  # Ojos Six Eyes cyan brillante
            "I": "#0077B6",  # Iris azul profundo
            "G": "#FFD166",  # Marco dorado de lentes redondos
            "L": "#AEF6FF",  # Cristal de lentes
            "V": "#1D2238",  # Suéter nerd azul marino oscuro
            "M": "#2F385C",  # Detalle tejido del suéter
            "T": "#E63946",  # Corbata roja nerd
            "N": "#F8F9FA",  # Cuello camisa blanca
            "R": "#7209B7",  # Libro de Python morado
            "Y": "#FFD700",  # Detalle dorado del libro
        }

        sprite = [
            "..........KKKK....KKKK..........",
            "........KKHHHHKKKKHHHHKK........",
            "......KKHHHHHHHHHHHHHHHHKK......",
            ".....KHHHHHHHHWWWHHHHHHHHHK.....",
            "....KHHHHHHWWWWWWWWWHHHHHHHK....",
            "...KHHHHHWWWWWWWWWWWWWHHHHHHK...",
            "..KHHHHWWWWWWWWWWWWWWWWWHHHHHK..",
            "..KHHHWWWWWWWWWWWWWWWWWWWHHHHK..",
            ".KHHHWWWWWWSSSSSSSSSSWWWWWWHHHK.",
            ".KHHWWWWSSSSSSSSSSSSSSSSWWWWHHK.",
            ".KHHWWWSSSSKFFFFFFFFKSSSSWWWHHK.",
            ".KHHWWSSSKKFFFFFFFFFFKKSSSWWHHK.",
            "..KHWSSSKFFFFFFFFFFFFFFKSSWWHK..",
            "..KHWSSKFFFFFFFFFFFFFFFFKSSWHK..",
            "...KWSKFFGGGGGGFFGGGGGGFFKSWK...",
            "....KKFFGLLLLLLGGLLLLLLGFFKK....",
            "....KFFFGLLCCLLFFLLCCLLGFFFK....",
            "....KFFFGLLIILLFFLLIILLGFFFK....",
            "....KFFFGGGGGGGFFGGGGGGGFFFK....",
            ".....KFFFFFFFFFFFFFFFFFFFFK.....",
            ".....KFFFFFFFFEFFFFFFFFFFFK.....",
            "......KFFFFFFFKKKFFFFFFFFK......",
            ".......KFFFFFFFFFFFFFFFFK.......",
            "........KKFFFFFFFFFFFFKK........",
            "......KKKKKKNNTTTTNNKKKKKK......",
            "....KKVVVVVVNNTTTTNNVVVVVVKK....",
            "...KVVVVMMMMVVNNNNVVMMMMVVVVK...",
            "..KVVVMMMMMMVVVTTVVVMMMMMMVVVK..",
            "..KVVVRRRRRRRRRRRRRRRRRRRRVVVK..",
            "..KVVVRYYYYYYYYYYYYYYYYYYRVVVK..",
            "..KVVVRRRRRRRRRRRRRRRRRRRRVVVK..",
            "...KKKKKKKKKKKKKKKKKKKKKKKKKK...",
        ]

        if mood == "happy":
            sprite[16] = "....KFFFGLLWWLLFFLLWWLLGFFFK...."
            sprite[17] = "....KFFFGLLCCLLFFLLCCLLGFFFK...."
            sprite[21] = "......KFFFFFKKKKKKKKFFFFFK......"
            sprite[22] = ".......KFFFFFWWWWWWFFFFFK......."
        elif mood == "blush":
            sprite[15] = "....KKFFGWWWWWWGGWWWWWWGFFKK...."
            sprite[16] = "....KFFFGWWWWWWFFWWWWWWGFFFK...."
            sprite[19] = ".....KFFBBBFFFFFFFFFFBBBFFK....."
            sprite[20] = ".....KFFBBBBFFFEFFFFBBBBFFK....."
            sprite[21] = "......KFFFFFFFKKKKFFFFFFFK......"
        elif mood == "annoyed":
            sprite[3] = ".....KHHHHHHHHWWWHHHHHTTHHK....."
            sprite[4] = "....KHHHHHHWWWWWWWWWHHTTHHHK...."
            sprite[14] = "...KWSKFFKKGGGGFFGGGGKKFFKSWK..."
            sprite[16] = "....KFFFGLLLLLLFFLLLLLLGFFFK...."
            sprite[17] = "....KFFFGSSSSSSFFSSSSSSGFFFK...."
            sprite[21] = "......KFFFFFFKKKKKKFFFFFFK......"
            sprite[22] = ".......KFFFFKFFFFFFKFFFFK......."

        # Encabezado visual en la ventana Turtle
        lapiz.goto(0, 225)
        lapiz.color("#00F0FF")
        lapiz.write("NERDJO: DOMINIO DEL CÓDIGO", align="center", font=("Courier", 13, "bold"))

        lapiz.goto(0, 200)
        lapiz.color("#FFD700")
        lapiz.write(
            f"TURNO: {turno}/{max_turnos}  |  CONFIANZA: {confianza}/100  |  PACIENCIA: {paciencia}/10",
            align="center",
            font=("Courier", 9, "bold"),
        )

        # Dibujo píxel por píxel con ciclos anidados
        tam_pixel = 10
        inicio_x = -160
        inicio_y = 175

        for fila in range(len(sprite)):
            for col in range(len(sprite[fila])):
                simbolo = sprite[fila][col]
                color = paleta.get(simbolo)
                if color is not None:
                    x = inicio_x + (col * tam_pixel)
                    y = inicio_y - (fila * tam_pixel)
                    lapiz.goto(x, y)
                    lapiz.color(color)
                    lapiz.begin_fill()
                    for _ in range(4):
                        lapiz.forward(tam_pixel)
                        lapiz.right(90)
                    lapiz.end_fill()

        etiquetas_estado = {
            "neutral": "ESTADO: ANALIZANDO TU LÓGICA",
            "happy": "ESTADO: IMPRESIONADO (SIX EYES)",
            "blush": "ESTADO: SONROJADO / SORPRENDIDO",
            "annoyed": "ESTADO: PERDIENDO LA PACIENCIA",
            "win": "¡VICTORIA! DOMINIO SUPERADO",
            "lose": "DERROTA: SESIÓN TERMINADA",
        }
        lapiz.goto(0, -185)
        lapiz.color("#FF4D94" if mood in ("blush", "lose") else "#00F0FF")
        lapiz.write(
            etiquetas_estado.get(mood, "ESTADO: ANALIZANDO TU LÓGICA"),
            align="center",
            font=("Courier", 10, "bold"),
        )

        pantalla.update()
    except Exception:
        pass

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
    """Lanzar una pregunta de programación de la lista y actualiza confianza, paciencia y emoción."""
    if len(banco_preguntas) == 0:
        return (
            "Nerdjo: '¡Ya cubrimos todas las preguntas de esta tanda!' (+15 Confianza)",
            confianza + 15,
            paciencia,
            "happy",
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
            "happy",
        )
    else:
        return (
            f"Nerdjo: 'Mm... no. {pregunta_data['explicacion']}' (-2 Paciencia)",
            max(0, confianza - 5),
            paciencia - 2,
            "annoyed",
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
            "blush",
        )
    else:
        return (
            f"Nerdjo (se congela y retrocede): '{linea['fallo']}' (-3 Paciencia)",
            max(0, confianza - 10),
            paciencia - 3,
            "annoyed",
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
            "annoyed",
        )

    tablero[f][c] = "Revisado"
    if zona == "Lentes":
        return (
            "Nerdjo: '¡Oye, no toques mis lentes! Aunque... se ve que te fijas en detalles.' (+15 Confianza, -1 Paciencia)",
            confianza + 15,
            paciencia - 1,
            "blush",
        )
    elif zona == "NERDJO":
        return (
            "Nerdjo: '¿Qué? ¿Tengo un error de sintaxis en la cara?' (+15 Confianza)",
            confianza + 15,
            paciencia,
            "blush",
        )
    else:
        return (
            f"Revisas '{zona}' y encuentras un apunte útil para repasar. (+10 Confianza)",
            confianza + 10,
            paciencia,
            "happy",
        )

def jugar_partida(pantalla, lapiz):
    """Ejecutar una partida completa en consola actualizando el gráfico en Turtle."""
    confianza = 0
    paciencia = 10
    turno = 1
    max_turnos = 8
    mood = "neutral"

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

        dibujar_nerdjo_turtle(pantalla, lapiz, mood, turno, max_turnos, confianza, paciencia)
        mostrar_interfaz(turno, max_turnos, confianza, paciencia, nivel_actual, dialogo)
        accion = pedir_opcion_valida(1, 3, "Elige acción (1-3): ")

        if accion == 1:
            dialogo, confianza, paciencia, mood = responder_reto(preguntas, confianza, paciencia)
        elif accion == 2:
            dialogo, confianza, paciencia, mood = tirar_coqueteo(coqueteos, confianza, paciencia)
        else:
            dialogo, confianza, paciencia, mood = explorar_apuntes(tablero, confianza, paciencia)

        if confianza >= 100:
            confianza = 100
            dibujar_nerdjo_turtle(pantalla, lapiz, "win", turno, max_turnos, confianza, paciencia)
            mostrar_interfaz(turno, max_turnos, confianza, paciencia, nivel_actual, dialogo)
            print("\n*** ¡GANASTE! Nerdjo quedó impresionado con tu lógica y tu estilo. ***")
            return True

        if paciencia <= 0:
            paciencia = 0
            dibujar_nerdjo_turtle(pantalla, lapiz, "lose", turno, max_turnos, confianza, paciencia)
            mostrar_interfaz(turno, max_turnos, confianza, paciencia, nivel_actual, dialogo)
            print("\n*** PERDISTE. Nerdjo se cansó de tus errores y coqueteos mal calculados. ***")
            return False

        turno += 1

    dibujar_nerdjo_turtle(pantalla, lapiz, "lose", max_turnos, max_turnos, confianza, paciencia)
    print(f"\n*** PERDISTE. Se acabaron los {max_turnos} turnos antes de llegar a 100 de Confianza. ***")
    return False

def main():
    """Función principal que organiza el programa y permite volver a jugar."""
    pantalla, lapiz = configurar_ventana_turtle()
    jugar_de_nuevo = True

    while jugar_de_nuevo:
        mostrar_reglas()
        jugar_partida(pantalla, lapiz)

        print("\n¿Quieres volver a jugar?")
        print("  1. Sí, iniciar otra sesión con Nerdjo")
        print("  2. No, salir del juego")
        opcion_final = pedir_opcion_valida(1, 2, "Elige una opción (1-2): ")

        if opcion_final == 2:
            jugar_de_nuevo = False
            print("\nNerdjo: 'Nos vemos en la próxima clase. ¡No olvides hacer tus commits!'")

    if pantalla is not None:
        try:
            pantalla.bye()
        except Exception:
            pass

if __name__ == "__main__":
    main()
