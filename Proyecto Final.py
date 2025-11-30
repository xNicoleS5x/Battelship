#Código hecho por: Nicole Sandoval y Fabián Araya
#Falta por solucionar que los jugadores no puedan colocar un barco en una casilla donde ya hay uno
import copy
def tablasVisuales(tablero):#Tablero visual del jugador al que se está atacando
    tableroR = copy.deepcopy(tablero)
    filas = 0

    for fila in tableroR:
        contador = 0
        for elemento in fila:
            if (elemento == 1):
                tableroR[filas][contador] = (254) #Barco tocado
            elif (elemento == 2):
                tableroR[filas][contador] = (120) #Barco hundido
            elif (elemento == 3):
                tableroR[filas][contador] = (178) #Casilla usada 
            else:
                tableroR[filas][contador] = (176) #Casilla agua
            contador += 1
        filas+=1

    for fila in tableroR: #Parte izquierda del cuadro que rodea el tablero
        fila.insert(0, 186)

    x = 65
    for fila in tableroR: #Letras al lado del tablero para que el jugador pueda ubicarse mejor 
        fila.insert(0, x)
        x += 1

    for fila in tableroR: #Parte derecha del cuadro que rodea al tablero 
        fila.append(186)

    tableroR.insert(0, [ 32, 32,  49,  50,  51,  52, 53, 54, 55, 56, 32]) #Números en la parte de arriba del tablero para que el jugador se ubique mejor 
    tableroR.insert(1, [32,201, 205, 205, 205, 205, 205, 205, 205, 205, 187]) #Parte de arriba del cuadro que rodea al tablero
    tableroR.append([32,200, 205, 205, 205, 205, 205, 205, 205, 205, 188]) #Parte de abajo del cuadro que rodea al tablero

    return(tableroR)
def tablasVisualesJ(tableroJ):#Tablero visual que vera el jugador que tiene el turno, en esta se puede ver los barcos
    tableroR = copy.deepcopy(tableroJ)
    filas = 0

    for fila in tableroR:
        contador = 0
        for elemento in fila:
            if (elemento == 1):
                tableroR[filas][contador] = (254) #Barco tocado
            elif (elemento == 2):
                tableroR[filas][contador] = (120) #Barco hundido
            elif (elemento == 3):
                tableroR[filas][contador] = (178) #Casilla usada 
            elif (elemento == 0):
                tableroR[filas][contador] = (176) #Casilla agua
            else:
                tableroR[filas][contador] = (239) #Casilla barco
            contador += 1
        filas+=1

    for fila in tableroR:#Parte izquierda del cuadro que rodea el tablero
        fila.insert(0, 186) 

    x = 65
    for fila in tableroR: #Letras al lado del tablero para que el jugador pueda ubicarse mejor 
        fila.insert(0, x)
        x += 1

    for fila in tableroR:#Parte derecha del cuadro que rodea al tablero 
        fila.append(186)

    tableroR.insert(0, [ 32, 32,  49,  50,  51,  52, 53, 54, 55, 56, 32]) #Números en la parte de arriba del tablero para que el jugador se ubique mejor 
    tableroR.insert(1, [32,201, 205, 205, 205, 205, 205, 205, 205, 205, 187])#Parte de arriba del cuadro que rodea al tablero
    tableroR.append([32,200, 205, 205, 205, 205, 205, 205, 205, 205, 188])#Parte de abajo del cuadro que rodea al tablero

    return(tableroR)
def transformacion(datoJ):#Transforma la casilla digitada al formato adecuado
        listaDatos = list(datoJ)
        fila = ord(listaDatos[0].lower()) #transforma la letra digita a código ASCII, en caso de que sea mayúscula la transforma en minúscula
        columna = int(listaDatos[1])

        filaR = int(chr(fila - 49)) #transforma el código ASCII a número
        columnaR = columna - 1

        return filaR, columnaR
def cabeBarco(direccion, tamaño,x, y,tablero):#Comprueba si el barco cabe en la dirección elejida o si hay un barco en esa dirección
    comprobacion = False
    if direccion == 'n':
        for i in range (tamaño):
            x = x - 1
            if x < -1 or tablero[x][y] != 0:
                comprobacion = True
    elif direccion == 's':
        for i in range (tamaño):
            x = x + 1
            if 0 <= x <= 8:
                if tablero[x-1][y] != 0:
                    comprobacion = True
            else:
                comprobacion = True
    elif direccion == 'e':
        for i in range(tamaño):
            y = y + 1
            if 0 <= y <= 8:
                if tablero[x][y-1] != 0:
                    comprobacion = True
            else:
                comprobacion = True
    elif direccion == 'o':
        for i in range (tamaño):
            y = y - 1
            if y < -1 or tablero[x][y] != 0:
                comprobacion = True
    return comprobacion
def colocacionBarcos(casillas,tablero,tamaño,x,y,):#Selecciona la dirección de los barcos
        direccion = input("Digite la dirección del barco, N = Norte, E = Este, S = Sur y O = Oeste: ").lower()
        condicion = True
        while condicion == True:#A prueba de fallos(Si el usuario no digita lo solicitado)
            if direccion != "s" and direccion != "e" and direccion != "o" and direccion != "n":
                direccion = input("Dirección inválida, vuelva a dijitar la dirección, N = Norte, E = Este, S = Sur y O = Oeste: ").lower()
                condicion = True
            else:
                condicion = False
        while cabeBarco(direccion, tamaño,x, y, tablero):#A prueba de fallos(Si la dirección escogida se sale del tablero)
            direccion = input("El barco se sale del tablero, vuelva a dijitar la dirección, N = Norte, E = Este, S = Sur y O = Oeste: ").lower()
        contador = 0
        listaB = []
        while contador < tamaño:#Coloca los barcos
            if direccion.lower() == "s":
                tablero[x][y] = casillas
                listaB.append([x,y])
                x += 1
            elif direccion.lower() == "e":
                tablero[x][y] = casillas
                listaB.append([x,y])
                y += 1
            elif direccion.lower() == "o":
                tablero[x][y] = casillas
                listaB.append([x,y])
                y = y-1
            elif direccion.lower() == "n":
                tablero[x][y] = casillas
                listaB.append([x,y])
                x = x-1
                
            contador += 1
        return(listaB)
def instruccioneBarcos(tamañoBarcos,tablero):#Muestra los barcos colocados, y llama a las funciones que colocan los barcos
    n=0 
    listaB = []
    #Barcos= 4=Destructor   5=Submarino    6=Submarino     7=Acorazado
    casilla=4 #Sube el número del barco que se va a colocar
    for i in tamañoBarcos: #Coloca los barcos
        print("Coloque sus barcos")
        casillaUtilzar = comprobacionCasilla(True,True,tablero)
        barco = colocacionBarcos(casilla, tablero, tamañoBarcos[n], casillaUtilzar[0],casillaUtilzar[1])
        listaB.append(barco)
        casilla +=1
        n +=1
        
        tableroM = tablasVisualesJ(tablero)#Muestra el tablero cada vez que se coloca un barco
        for fila2 in tableroM:
            for elemento1 in fila2:
                caracter = bytes([elemento1]).decode('cp437') #Convierte números en codigo ASCII extendido 
                print(caracter, end=' ')
            print()  # Salto de línea por fila

    return(listaB)
def comprobacionCasilla(condicion1,colocacion,tablero):#Selecciona la dirección del barco y comprueba que sea valida
    condicion2 = True
    while condicion1==True:#A prueba de errores(Comprueba si la dirección puesta este en del tablero)
        casillaBarco = input("Seleccione una casilla: ")
        while condicion2==True:#A prueba de errores(Comprueba que los caracteres de la dirección puesta sean validos)
            if len(casillaBarco)!=2 or not casillaBarco[0].isalpha() or not casillaBarco[1].isdigit():#Comprueba que la cantidad de caracteres sea 2 y que el orden sea (letra,número)
                casillaBarco = input("Dirección invalida, debe ser (letra,numero). Intentelo de nuevo: ")
                condicion2 = True
            elif 105 <= ord(casillaBarco[0].lower()) or  ord(casillaBarco[0].lower()) <= 96:#Comprueba que la letra enviada a la funcion no se salga del rango
                casillaBarco = input("Dirección invalida, debe de estar en el rango de (A1),(H8). Intentelo de nuevo: ")
                condicion1 = True
            
            else:
                condicion2 = False
        condicion2 = True
        
        casillaTransformacion = transformacion(casillaBarco)
        if 0 <= casillaTransformacion[0] < 8 and 0 <= casillaTransformacion[1] < 8:#Comprueba si la dirección puesta este en del tablero
            condicion1 = False
        else:
            print("Dirección inválida, debe de estar en el rango de (A1),(H8). Intentelo de nuevo")
            condicion1 = True
        if colocacion == True and condicion1 == False:#Ocorre solo cuando se estan colocando barcos
            if tablero[casillaTransformacion[0]][casillaTransformacion[1]] != 0:#Comprueba si hay un barco en esa casilla
                print("Ya hay un barco en esa dirección. Intentelo de nuevo: ")
                condicion1 = True
            else:
                condicion1 = False

    return casillaTransformacion
def ataque(tablero, listaB, listaBC):#Cambiar casilla, turno de ataque
    print("Ataque el tablero enemigo")
    condicion=True
    while condicion == True:#Comprueba que el jugador no le de a una casilla anteriormente escogida
        casillaUtilzar1 = comprobacionCasilla(True,False,tablero)
        casillaUtilzar = list(casillaUtilzar1)
        
        if tablero[casillaUtilzar[0]][casillaUtilzar[1]] == 0:
            tablero[casillaUtilzar[0]][casillaUtilzar[1]] = 3 
            condicion=False
        elif tablero[casillaUtilzar[0]][casillaUtilzar[1]] == 4 or tablero[casillaUtilzar[0]][casillaUtilzar[1]] == 5 or tablero[casillaUtilzar[0]][casillaUtilzar[1]] == 6 or tablero[casillaUtilzar[0]][casillaUtilzar[1]] == 7:
            tablero[casillaUtilzar[0]][casillaUtilzar[1]] = 1 
            condicion=False
        elif tablero[casillaUtilzar[0]][casillaUtilzar[1]] == 1 or tablero[casillaUtilzar[0]][casillaUtilzar[1]] == 2 or tablero[casillaUtilzar[0]][casillaUtilzar[1]] == 3:
            print("Ya ha seleccionado esa casilla, escoja otra")
            condicion=True
    filaB = 0
    
    for fila in listaB: #Eliminación a lista barcos 
        elementoB = 0
        for elemento in fila:
            if elemento[0] == casillaUtilzar[0] and elemento[1] == casillaUtilzar[1]:
                del listaB[filaB][elementoB]
            elementoB += 1
        filaB += 1

    contador = 0
    for fila1 in listaB: #Cambio a barcos cuando estan completamente hundidos
        if len(fila1) == 0:
            filaC = listaBC[contador]
            for elemento1 in filaC:
                tablero[elemento1[0]][elemento1[1]] = 2
        contador += 1

    return listaB
def comprobacionGanador(barcos1, barcos2,jugador): #Comprueba los ganadores según la eliminación de la lista de barcos
    if jugador == False:
        for fila1 in barcos1:
            if len(fila1) != 0:
                condicion = True
            else:
                condicion = False

    elif jugador == True:
        for fila2 in barcos2:
            if len(fila2) != 0:
                condicion = True
            else:
                condicion = False

    return condicion
def juegoPorJugador(nombre, tableroE, tableroA, listaBarcos, listaBarcosCopia): #Repite las acciones por cada turno de los jugadores en el sistema de ataque
    print("Es turno del jugador ", nombre, "\n Mucha suerte")
    listaBA = ataque(tableroE, listaBarcos, listaBarcosCopia)
    print("Tablero enemigo")
    tableroEnemigo = tablasVisuales(tableroE)
    for fila2 in tableroEnemigo:
        for elemento1 in fila2:
            caracter = bytes([elemento1]).decode('cp437') #Convierte números en código ASCII extendido 
            print(caracter, end=' ')
        print()
    print("Su tablero ")
    tableroAliado = tablasVisualesJ(tableroA)
    for fila2 in tableroAliado:
        for elemento1 in fila2:
                caracter = bytes([elemento1]).decode('cp437') #Convierte números en código ASCII extendido 
                print(caracter, end=' ')
        print()
    return listaBA

nombreJugador1 = input("Digite el nombre del jugador 1: ")
nombreJugador2 = input("Digite el nombre del jugador 2: ")
print("Fases del juego \n Fase de colocación: \n Cada jugador contará con 4 barcos, un destructor, dos submarinos y un acorazado. \n Se colocarán sus 4 barcos en su tablero sin que el jugador enemigo vea y luego el siguiente jugador colocará sus barcos.\n \n Fase de guerra: \n Cada turno el jugador deberá escoger una casilla, si hay un barco en la casilla, este se hundirá y se le mostrará \n si en la casilla hay agua será una casilla usada y no la podrá volver a utilizar. \n De igual forma el jugador contrario realizara los mismos pasos en su turno\n \n Fase final: \n Cuando un jugador se quede sin barcos perderá y se le concederá la victoria al otro. \n")

tablero1L =[#Tablero logico del jugador 1
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0]
]
tablero2L = [#Tablero logico del jugador 2
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0]
]
listabarcosJ1 = []
listabarcosJ2 = []
tamañoBarcos = [2,3,3,4] #Contiene el tamaño de los 4 barcos

#Sección donde los jugadores eligen sus barcos
print("Turno colocar de",nombreJugador1)
todosB1 = instruccioneBarcos(tamañoBarcos,tablero1L)
listabarcosJ1 = todosB1
listaBarcos1Copia = copy.deepcopy(todosB1) #Copia de lista de la posición de los barcos para poder tener las cordenadas sin eliminar
print("Turno colocar de",nombreJugador2)
todosB2 = instruccioneBarcos(tamañoBarcos,tablero2L)
listabarcosJ2 = todosB2
listaBarcos2Copia = copy.deepcopy(todosB2) #Copia de lista de la posición de los barcos para poder tener las cordenadas sin eliminar

#Sección donde los jugadores atacan y se decide el ganador 
compro = True 
jugador = True
while compro == True: #Cambia los turnos de jugadores mandando las cosas necesarias para las funciones según el jugador 
    if jugador == True:
        listabarcosJ2 = juegoPorJugador(nombreJugador1, tablero2L, tablero1L, listabarcosJ2, listaBarcos2Copia)
        compro = comprobacionGanador(listabarcosJ1, listabarcosJ2,jugador)
        jugador = False

    else:
        if compro == True:
            listabarcosJ1 = juegoPorJugador(nombreJugador2, tablero1L, tablero2L, listabarcosJ1, listaBarcos1Copia)
            compro = comprobacionGanador(listabarcosJ1, listabarcosJ2,jugador)
            jugador = True
tablero1M = tablasVisualesJ(tablero1L)
tablero2M = tablasVisualesJ(tablero2L)
if jugador == False: #Imprime los tableros de ambos jugadores e indica cual es el ganador
    print("Gana " + nombreJugador1 + " felicidades \n Su tablero")
    for fila2 in tablero1M:
        for elemento1 in fila2:
            caracter = bytes([elemento1]).decode('cp437') #Convierte números en codigo ASCII extendido 
            print(caracter, end=' ')
        print()
    print("Tablero enemigo")
    for fila2 in tablero2M:
        for elemento1 in fila2:
            caracter = bytes([elemento1]).decode('cp437') #Convierte números en código ASCII extendido 
            print(caracter, end=' ')
        print()
elif jugador == True:
    print("Gana " + nombreJugador2 + " felicidades \n Su tablero")
    for fila2 in tablero2M:
        for elemento1 in fila2:
            caracter = bytes([elemento1]).decode('cp437') #Convierte números en código ASCII extendido 
            print(caracter, end=' ')
        print()

    print("Tablero enemigo")
    for fila2 in tablero1M:
        for elemento1 in fila2:
            caracter = bytes([elemento1]).decode('cp437') #Convierte números en código ASCII extendido 
            print(caracter, end=' ')
        print()