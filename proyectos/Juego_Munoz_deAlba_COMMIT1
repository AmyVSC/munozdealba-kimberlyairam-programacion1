# Nombre del juego: Nerdjo: Sesión en el Dominio del Código
# Integrantes: Kimberly Airam Muñoz de Alba (Código: 222698443)
# Fecha: 18 de noviembre de 2026
# Materia: Programación I (V2213) - Licenciatura en Creatividad Digital (CUGDL)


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


mostrar_reglas()
nivel = elegir_nivel()
print(f"Ruta seleccionada: Nivel {nivel}")