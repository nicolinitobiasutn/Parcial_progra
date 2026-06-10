from pruebas import *

def menu():

    votos = []

    while True:

        print("\n===== MENU PRINCIPAL =====")
        print("1. Cargar votos")
        print("2. Mostrar votos")
        print("3. Partidos con menos del 10%")
        print("4. Partidos con menos del 15%")
        print("5. Partidos con menos del 20%")
        print("6. Partidos con mas de 500 votos")
        print("7. Partidos con mas de 1000 votos")
        print("8. Partido menos votado")
        print("9. Partido mas votado")
        print("10. Verificar segunda vuelta")
        print("11. Hardcodear vector")
        print("12. Ordenar nombres")
        print("13. Salir")

        opcion = int(input("Ingrese una opcion: "))

        match opcion:

            case 1:

                votos = cargar_votos (5)

                print("Carga realizada correctamente")

            case 2:

                if len(votos) > 0:

                    mostrar_votos(votos)

                else:

                    print("Primero debe cargar votos")

            case 3:

                if len(votos) > 0:

                    mostrar_menores_porcentaje(votos,10)

                else:

                    print("Primero debe cargar votos")

            case 4:
                mostrar_menores_porcentaje(votos,15)
                

            case 5: 
                mostrar_menores_porcentaje(votos,20)

            case 6:

                if len(votos) > 0:

                    mostrar_partidos_mayores(votos,500)

                else:

                    print("Primero debe cargar votos")

            case 7:

                if len(votos) > 0:

                    mostrar_partidos_mayores(votos,1000)

                else:

                    print("Primero debe cargar votos")

            case 8:

                if len(votos) > 0:

                    mostrar_menos_votado(votos)

                else:

                    print("Primero debe cargar votos")

            case 9:

                if len(votos) > 0:

                    mostrar_encima_promedio(votos)

                else:

                    print("Primero debe cargar votos")

            case 10:

                if len(votos) > 0:

                    verificar_segunda_vuelta(votos)

                else:

                    print("Primero debe cargar votos")

            case 11:

                votos = hardcodear()

                print("Vector hardcodeado correctamente")

            case 12:

                ordenar_nombres()

            case 13:

                print("Saliendo del programa...")
                break

            case _:

                print("Opcion invalida")