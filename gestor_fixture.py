def inicializar_fixture(archivo, lista_partidos):

    try:
        with open(archivo, "x", encoding="utf-8") as f:
            f.writelines(lista_partidos)

        return True

    except FileExistsError:
        return False


def mostrar_partidos(archivo, solo_pendientes=False):

    with open(archivo, "r", encoding="utf-8") as f:
        lineas = f.readlines()

    print("\nID | FECHA | LOCAL | GL | VISITANTE | GV | ESTADO")
    print("-" * 90)

    for linea in lineas:

        datos = linea.strip().split("|")

        if solo_pendientes and datos[6] != "Pendiente":
            continue

        print(
            f"{datos[0]} | {datos[1]} | {datos[2]} | {datos[3]} | {datos[4]} | {datos[5]} | {datos[6]}"
        )


def actualizar_resultado(archivo, id_buscado, goles_l, goles_v):

    with open(archivo, "r", encoding="utf-8") as f:
        lineas = f.readlines()

    encontrado = False

    for i in range(len(lineas)):

        datos = lineas[i].strip().split("|")

        if datos[0] == id_buscado:

            datos[3] = goles_l
            datos[5] = goles_v
            datos[6] = "Jugado"

            lineas[i] = "|".join(datos) + "\n"

            encontrado = True
            break

    if encontrado:

        with open(archivo, "w", encoding="utf-8") as f:
            f.writelines(lineas)

        return True

    return False