#importamos la función para selecciones al azar y para detener el código
import random
import sys

#Busqueda lineal
def busqueda_lineal(lista, objetivo):
    for elemento in lista:
        if elemento == objetivo:
            return True
    return False

#Bubble sort

def bubble_sort(lista):
    n = len(lista)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista

#niveles de dificultad#
Fácil = ["sillon", "perro", "pared" ]
Medio = ["teclado", "edificio", "montaña" ]
Dificil = ["esternocleidomastoideo", "ornitorrinco", "electrocutado"]


#Presentación del juego#
a= int(input("Bienvenido al juego del ahorcado, deseas jugar? 1) Si, 2) No\n"))
if a == 2:
    print("Hasta luego")
    sys.exit()
#Menu de selección de dificultad#
b = int(input("Por favor elige el nivel de dificultad: 1) Fácil, 2) Medio, 3) Dificil\n"))
if b == 1:

    #Escogemos una palabra random de la dificultad que elegimos#
    palabra = random.choice(Fácil)

    #Creamos una lista como tablero, el tamaño de la lista es de la cantidad de elementos en la palabra a adivinar
    Tablero = ["_"] * len(palabra)

    #Una variable para mostrar al jugador que letras ya a utilizados y que no repita
    adivinadas = []

    Intentos = 6


    while Intentos > 0 :

        #Representación gráfica del ahorcado#

        if Intentos == 5:
            print(" |\n O")

        elif Intentos == 4:
            print(" |\n O\n |")

        elif Intentos == 3:
            print(" |\n O\n-|")

        elif Intentos == 2:
            print(" |\n O\n-|-")

        elif Intentos == 1:
            print(" |\n O\n-|-\n-")

            
        #Le mostramos al jugador el tablero con su progreso adivinando la palabra, y los intentos que le quedan#
        print(f"Palabra: {Tablero}")
        print("Intentos restantes:", Intentos)

        #Organizamos las letras que va introduciendo el jugador por su Unicode y que luego sea mas facil organizarlas en el tablero#

        bubble_sort(adivinadas)
        print("letras Utilizadas", adivinadas)

        #Convertimos a minuscula cualquier letra introducida#

        letra = input ("Por favor, introduzca su letra\n").lower()

        #Comprobamos que el usuario introduzca solo un caracter y que sea una letra válida y no otro tipo de caracter como números#

        if len(letra) != 1 or not letra.isalpha():

            print("Caracter equivocado, introduzca algo válido")
            continue
        if busqueda_lineal(adivinadas, letra):
            print("Ya habías intentado esa letra.")
            continue
        
        #Metemos la letra que puso el jugador, en la lista de palabras utilizadas#
        adivinadas.append(letra)

        #Usamos la busqueda lineal para comprobar que la letra introducida está dentro de la palabra a adivinar, y a su vez, convertimos la palabra a adivinar en una lista con list()
    
        if busqueda_lineal(list(palabra), letra):
            print("¡Correcto!")

        #Utilizamos un ciclo FOR para ordenar la letra adivinada en el tablero en su lugar correspondiente#

            for i in range(len(palabra)):
                if palabra[i] == letra:
                    Tablero[i] = letra
        else:
            print("Incorrecto.")
            Intentos -= 1

        #Si ya no hay casillas vacías en el tablero, muestra un mensaje de felicitaciones, en caso contrario, mostrar que perdió el juego
    if "_" not in Tablero:
        print("\n¡Felicidades! Adivinaste la palabra:", palabra)
    else:
        print(" |\n O\n-|-\n--")
        print("\nPerdiste. La palabra era:", palabra)

elif b == 2:
    palabra = random.choice(Medio)
    Tablero = ["_"] * len(palabra)
    adivinadas = []
    Intentos = 6
    while Intentos > 0 :

        if Intentos == 5:
            print(" |\n O")

        elif Intentos == 4:
            print(" |\n O\n |")

        elif Intentos == 3:
            print(" |\n O\n-|")

        elif Intentos == 2:
            print(" |\n O\n-|-")

        elif Intentos == 1:
            print(" |\n O\n-|-\n-")

        print(f"Palabra: {Tablero}")
        print("Intentos restantes:", Intentos)

        bubble_sort(adivinadas)
        print("letras Utilizadas", adivinadas)
        
        letra = input ("Por favor, introduzca su letra\n").lower()
        
        if len(letra) != 1 or not letra.isalpha():
            print("Caracter equivocado, introduzca algo válido")
            continue
        if busqueda_lineal(adivinadas, letra):
            print("Ya habías intentado esa letra.")
            continue
        
        adivinadas.append(letra)

        if busqueda_lineal(list(palabra), letra):
            print("¡Correcto!")
       
            for i in range(len(palabra)):
                if palabra[i] == letra:
                    Tablero[i] = letra
        else:
            print("Incorrecto.")
            Intentos -= 1



    if "_" not in Tablero:
        print("\n¡Felicidades! Adivinaste la palabra:", palabra)
    else:
        print(" |\n O\n-|-\n--")
        print("\nPerdiste. La palabra era:", palabra)

elif b == 3: 
    palabra = random.choice(Dificil)
    Tablero = ["_"] * len(palabra)
    adivinadas = []
    Intentos = 6
    while Intentos > 0 :

        if Intentos == 5:
            print(" |\n O")

        elif Intentos == 4:
            print(" |\n O\n |")

        elif Intentos == 3:
            print(" |\n O\n-|")

        elif Intentos == 2:
            print(" |\n O\n-|-")

        elif Intentos == 1:
            print(" |\n O\n-|-\n-")

        print(f"Palabra: {Tablero}")
        print("Intentos restantes:", Intentos)

        bubble_sort(adivinadas)
        print("letras Utilizadas", adivinadas)
        
        letra = input ("Por favor, introduzca su letra\n").lower()
        
        if len(letra) != 1 or not letra.isalpha():
            print("Caracter equivocado, introduzca algo válido")
            continue
        if busqueda_lineal(adivinadas, letra):
            print("Ya habías intentado esa letra.")
            continue
        
        adivinadas.append(letra)

        if busqueda_lineal(list(palabra), letra):
            print("¡Correcto!")
        
            for i in range(len(palabra)):
                if palabra[i] == letra:
                    Tablero[i] = letra
        else:
            print("Incorrecto.")
            Intentos -= 1



    if "_" not in Tablero:
        print("\n¡Felicidades! Adivinaste la palabra:", palabra)
    else:
        print(" |\n O\n-|-\n--")
        print("\nPerdiste. La palabra era:", palabra)
        


