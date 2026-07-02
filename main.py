from gestor_fixture import (
    inicializar_fixture,
    mostrar_partidos,
    actualizar_resultado
)

PARTIDOS_BASE = [

"1|Grupo A - 11/06|México|-|Sudáfrica|-|Pendiente\n",
"2|Grupo A - 11/06|Corea del Sur|-|UEFA 4|-|Pendiente\n",
"3|Grupo A - 18/06|UEFA 4|-|Sudáfrica|-|Pendiente\n",
"4|Grupo A - 18/06|México|-|Corea del Sur|-|Pendiente\n"

]


def main():

    archivo = "fixture.txt"

    while True:

        print("\n===== FIXTURE MUNDIAL 2026 =====")
        print("1. Inicializar Fixture")
        print("2. Ver todos")
        print("3. Ver pendientes")
        print("4. Cargar resultado")
        print("5. Salir")

        op = input("Opción: ")

        if op == "1":

            if inicializar_fixture(archivo, PARTIDOS_BASE):
                print("Fixture creado")

            else:
                print("El archivo ya existe")

        elif op == "2":

            try:
                mostrar_partidos(archivo)

            except FileNotFoundError:
                print("Primero inicializá")

        elif op == "3":

            try:
                mostrar_partidos(
                    archivo,
                    solo_pendientes=True
                )

            except FileNotFoundError:
                print("Primero inicializá")

        elif op == "4":

            try:

                idp = input("ID: ")
                gl = input("Goles local: ")
                gv = input("Goles visitante: ")

                if actualizar_resultado(
                    archivo,
                    idp,
                    gl,
                    gv
                ):
                    print("Resultado actualizado")

                else:
                    print("Partido inexistente")

            except FileNotFoundError:
                print("Primero inicializá")

        elif op == "5":
            break

        else:
            print("Opción inválida")


main()