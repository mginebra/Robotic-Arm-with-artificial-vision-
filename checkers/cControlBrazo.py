
import serial, time
import math

class control_brazo:
    #----------------atributos------------------
    #afuera="140:80;39*0#"      #posicion de descanso [140,80,39]
    #opcion=1;                   #opcion de mover,recoger,soltar
    ser = serial.Serial()
    matriz=[];                  #matris de posiciones de la tabla
            
    for i in range(65):
        matriz.append([0]*3)
    #matris de posiciones
    matriz[0]=[99,143,60]
    matriz[1]=[96,142,58]
    matriz[2]=[94,139,54]
    matriz[3]=[91,139,57]
    matriz[4]=[89,139,57]
    matriz[5]=[86,139,57]
    matriz[6]=[83,139,57]
    matriz[7]=[81,139,57]
    matriz[8]=[99,141,51]
    matriz[9]=[97,141,47]
    matriz[10]=[94,138,48]
    matriz[11]=[92,138,46]
    matriz[12]=[88,136,48]
    matriz[13]=[85,136,48]
    matriz[14]=[82,139,48]
    matriz[15]=[79,137,51]
    matriz[16]=[101,131,43]
    matriz[17]=[97,131,43]
    matriz[18]=[94,131,42]
    matriz[19]=[92,131,42]
    matriz[20]=[88,131,42]
    matriz[21]=[85,131,42]
    matriz[22]=[82,135,43]
    matriz[23]=[79,133,43]
    matriz[24]=[101,132,37]
    matriz[25]=[98,132,36]
    matriz[26]=[95,130,36]
    matriz[27]=[92,130,36]
    matriz[28]=[88,130,36]
    matriz[29]=[85,129,35]
    matriz[30]=[82,127,35]
    matriz[31]=[79,131,39]
    matriz[32]=[101,125,33]
    matriz[33]=[99,125,32]
    matriz[34]=[96,125,32]
    matriz[35]=[92,125,29]
    matriz[36]=[89,125,29]
    matriz[37]=[86,125,30]
    matriz[38]=[82,127,30]
    matriz[39]=[78,127,32]
    matriz[40]=[103,124,27]
    matriz[41]=[100,124,27]
    matriz[42]=[96,122,26]
    matriz[43]=[92,123,26]
    matriz[44]=[88,123,26]
    matriz[45]=[85,123,26]
    matriz[46]=[81,123,26]
    matriz[47]=[78,125,26]
    matriz[48]=[103,121,22]
    matriz[49]=[100,121,21]
    matriz[50]=[96,121,19]
    matriz[51]=[92,121,19]
    matriz[52]=[88,121,19]
    matriz[53]=[85,121,19]
    matriz[54]=[82,119,23]
    matriz[55]=[77,119,23]
    matriz[56]=[105,118,16]
    matriz[57]=[102,118,14]
    matriz[58]=[97,118,13]
    matriz[59]=[93,116,13]
    matriz[60]=[88,116,13]
    matriz[61]=[84,116,13]
    matriz[62]=[80,121,16]
    matriz[63]=[76,121,15]
    matriz[64]=[125,94,25]  #este ultimo es la posicion del descanso o afuera

    #inicializador
    def __init__(seft,serial):
        seft.tiempo=0.5
        seft.ser=serial
        seft.ser.open()
        time.sleep(seft.tiempo)
    #-----------------metodos------------------"""
    def getRecoger(seft):
        dato="90:90;90*1#"
        seft.ser.write(dato.encode())
        print("recogiendo...")

    def getSoltar(seft):
        dato="0:0;0*2#"
        seft.ser.write(dato.encode())
        print("poniendo...")

    def getMoverI(seft, nPos):
        dato=str(seft.matriz[nPos][0])+":"+str(seft.matriz[nPos][1])+";"+str(seft.matriz[nPos][2])+"*3#"
        seft.ser.write(dato.encode())
        print("dato enviado: ",dato, "moviendo...")

    def getMoverM(seft, xf, yf):
        pPos=xf*8+yf;
        seft.getMoverI(pPos)

    def getDescanzar(seft):
        seft.getMoverI(64)
        print("moviendo afuera...")
        
    def moverA(seft,nombre):
        f = open(nombre)
        movimientos = f.readline()
        f.close()
        indice = 0
        lista = movimientos
        while(indice<len(lista)):
            letra = lista[indice]
            seft.ser.write(lista[indice].encode())
            time.sleep(0.030)
            indice = indice + 1
    def ganar(seft):
        seft.moverA('ganar.txt')

    def getMover(seft, xi, yi, xf, yf):
        
        #mover al posicion inicial
        posicion=xi*8+yi;
        nombre = "levantar"+str(posicion)+".txt"
        ##levantar ficha
        seft.moverA(nombre)
        ##set pinza a valor preestablecido cerrado
        seft.ser.write(b'm')
        ##mover a posicion origen
        time.sleep(seft.tiempo)
        seft.ser.write(b'p')
        ##mover ficha bajada
        posicion=xf*8+yf;
        nombre = "bajar"+str(posicion)+".txt"
        ##levantar ficha
        seft.moverA(nombre)
        time.sleep(seft.tiempo)
        seft.ser.write(b'n')
        ##mover a posicion origen
        time.sleep(seft.tiempo)
        ##subir brazo
        seft.moverA('subir.txt')
        time.sleep(seft.tiempo)
        seft.ser.write(b'p')
        ##mover a posicion origen primaria
        time.sleep(seft.tiempo)
        seft.ser.write(b'o')

        #verificamos si comio
        dist=math.fabs(xf-xi)
        if dist==2:
            time.sleep(seft.tiempo)
            xp=int((xf+xi)/2)
            yp=int((yf+yi)/2)

            posicion=xp*8+yp;
            nombre = "levantar"+str(posicion)+".txt"
            ##levantar ficha
            seft.moverA(nombre)
            ##set pinza a valor preestablecido cerrado
            seft.ser.write(b'm')
            ##mover a posicion origen
            time.sleep(seft.tiempo)
            seft.ser.write(b'p')
            ##mover ficha bajada
            time.sleep(seft.tiempo)
            ##mover a lado izquierdo
            seft.moverA('comer.txt')
            time.sleep(seft.tiempo)
            ##mover a posicion origen primaria
            seft.ser.write(b'o')
        else:
            time.sleep(seft.tiempo)
            seft.ser.write(b'o') #descanzar (esperara turno)
        
    def getPuertoArduino(seft):
        sArduino = ser.readline()
        print(aArduino)

