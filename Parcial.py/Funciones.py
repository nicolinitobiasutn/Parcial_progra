def verificar_numero(cadena:str) -> bool:

    for i in range(len(cadena)):

        codigo = ord(cadena[i])

        if codigo < 48 or codigo > 57:

            return False

    return True


def cargar_votos(cantidad:int) -> list:

    votos = []

    for i in range(cantidad):

        while True:

            dato = input(f"Ingrese votos partido {i+1}: ")

            if verificar_numero(dato):

                numero = int(dato)

                if numero > 0:

                    votos.append(numero)
                    break

            print("Error, reingrese.")
    
    return votos

def sumar_lista(lista:list):
    acumulador = 0
    for i in range(len(lista)):

        acumulador += lista[i]
    return acumulador

def calcular_promedio(votos:list)-> float:
    suma = sumar_lista(votos)
    promedio = suma / len(votos)
    return promedio

def mostrar_partido(numero:int, votos:int, porcentaje:float) -> None:

    print(f"Partido {numero}")
    print(f"Votos: {votos}")
    print(f"Porcentaje: {porcentaje:.2f}%")



def mostrar_votos(votos:list):

    total = sumar_lista(votos)

    print("LISTADO")

    for i in range(len(votos)):

        porcentaje = calcular_porcentaje(votos[i], total)

        print(f"Partido {i+1} - votos: {votos[i]} - {porcentaje:.2f}%")

    print(f"Cantidad partidos: {len(votos)}")
    print(f"Total votos: {total}")
    
    
    
def calcular_porcentaje(votos:int, total:float) -> float:

    return votos * 100 / total

def mostrar_menores_porcentaje(votos:list, limite:int) -> None:

    print(f"\nPARTIDOS CON MENOS DEL {limite}% DE VOTOS\n")

    total = sumar_lista(votos)

    porcentaje_acumulado = 0
    flag = False

    for i in range(len(votos)):

        porcentaje = calcular_porcentaje(votos[i], total)

        if porcentaje < limite:

            flag = True

            porcentaje_acumulado += porcentaje

            mostrar_partido(
                i + 1,
                votos[i],
                porcentaje
            )

    if flag:

        print(f"Porcentaje acumulado: {porcentaje_acumulado:.2f}%")

    else:

        print("No hay partidos con esas características")

def mostrar_partidos_mayores(votos:list, limite:int) -> None:

    print(f"\nPARTIDOS CON MÁS DE {limite} VOTOS\n")

    total_votos = sumar_lista(votos)

    suma = 0
    cantidad = 0
    flag = False

    for i in range(len(votos)):

        if votos[i] > limite:

            flag = True

            porcentaje = calcular_porcentaje(
                votos[i],
                total_votos
            )

            mostrar_partido(
                i + 1,
                votos[i],
                porcentaje
            )

            suma += votos[i]
            cantidad += 1

    if flag:

        promedio = suma / cantidad

        print(f"Suma votos: {suma}")
        print(f"Cantidad partidos: {cantidad}")
        print(f"Promedio: {promedio:.2f}")

    else:

        print("No hay partidos con esas características")

def mostrar_menos_votado(votos:list):
    total_votos = sumar_lista(votos)
    menor = votos[0]
    posicion = 0

    for i in range(len(votos)):

        if votos[i] < menor:

            menor = votos[i]
            posicion = i

    porcentaje = menor * 100 / total_votos

    print("\nPARTIDO MENOS VOTADO\n")

    print(f"Partido {posicion+1}")
    print(f"Votos: {menor}")
    print(f"Porcentaje: {porcentaje:.2f}%")

def mostrar_encima_promedio(votos:list) -> None:

    total_votos = sumar_lista(votos)

    promedio = calcular_promedio(votos)

    porcentaje_acumulado = 0

    flag = False

    print("\nPARTIDOS POR ENCIMA DEL PROMEDIO\n")

    for i in range(len(votos)):

        if votos[i] > promedio:

            flag = True

            porcentaje = calcular_porcentaje(votos[i], total_votos)

            porcentaje_acumulado += porcentaje

            mostrar_partido(i + 1, votos[i], porcentaje)

    if flag:

        print(f"Promedio general: {promedio:.2f}")
        print(f"Porcentaje acumulado: {porcentaje_acumulado:.2f}%")

    else:

        print("No hay partidos por encima del promedio")

def verificar_segunda_vuelta(votos:list):
    total_votos = sumar_lista(votos)
    mayor = votos[0]
    posicion = 0

    for i in range(len(votos)):

        if votos[i] > mayor:

            mayor = votos[i]
            posicion = i

    porcentaje = mayor * 100 / total_votos

    if porcentaje <= 50:

        print("Debe realizarse una segunda vuelta electoral")

    else:

        print("No debe realizarse una segunda vuelta electoral")

        print(f"Partido ganador: {posicion+1}")
        print(f"Votos: {mayor}")
        print(f"Porcentaje: {porcentaje:.2f}%")



def hardcodear():

    votos = [888,555,333,1850,999,777,1400,180,2500,60]

    return votos


def ordenar_nombres():

    lista_nombres = [
        "Frente UTN",
        "Alianza Scarafilo",
        "La libertad de Baus",
        "Unidad de Python",
        "Frente de Java"
    ]

    for i in range(len(lista_nombres)-1):

        for j in range(i+1, len(lista_nombres)):

            if lista_nombres[i] > lista_nombres[j]:

                aux = lista_nombres[i]
                lista_nombres[i] = lista_nombres[j]
                lista_nombres[j] = aux

    print("\nLISTA ORDENADA\n")

    for i in range(len(lista_nombres)):

        print(lista_nombres[i])