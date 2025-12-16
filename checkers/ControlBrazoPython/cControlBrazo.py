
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
    matriz[0]=[98,127,74]
    matriz[1]=[98,127,74]
    matriz[2]=[95,127,74]
    matriz[3]=[94,120,70]
    matriz[4]=[90,120,70]
    matriz[5]=[89,120,68]
    matriz[6]=[86,126,71]
    matriz[7]=[83,126,72]
    matriz[8]=[102,120,61]
    matriz[9]=[98,120,61]
    matriz[10]=[96,125,60]
    matriz[11]=[93,115,60]
    matriz[12]=[92,121,61]
    matriz[13]=[90,121,61]
    matriz[14]=[87,121,61]
    matriz[15]=[83,123,62]
    matriz[16]=[104,110,53]
    matriz[17]=[100,110,53]
    matriz[18]=[97,110,53]
    matriz[19]=[95,108,53]
    matriz[20]=[92,111,53]
    matriz[21]=[88,111,53]
    matriz[22]=[85,111,53]
    matriz[23]=[83,112,52]
    matriz[24]=[104,110,46]
    matriz[25]=[100,110,46]
    matriz[26]=[97,110,45]
    matriz[27]=[93,110,45]
    matriz[28]=[92,110,44]
    matriz[29]=[89,110,44]
    matriz[30]=[85,107,45]
    matriz[31]=[81,107,45]
    matriz[32]=[104,108,40]
    matriz[33]=[102,106,36]
    matriz[34]=[98,106,36]
    matriz[35]=[94,106,36]
    matriz[36]=[90,106,36]
    matriz[37]=[89,105,36]
    matriz[38]=[84,105,38]
    matriz[39]=[82,109,40]
    matriz[40]=[106,103,33]
    matriz[41]=[102,103,33]
    matriz[42]=[99,103,25]
    matriz[43]=[94,103,25]
    matriz[44]=[92,103,25]
    matriz[45]=[89,103,25]
    matriz[46]=[84,106,32]
    matriz[47]=[82,106,32]
    matriz[48]=[107,102,18]
    matriz[49]=[103,103,17]
    matriz[50]=[99,103,17]
    matriz[51]=[94,103,17]
    matriz[52]=[92,103,17]
    matriz[53]=[89,103,24]
    matriz[54]=[85,103,24]
    matriz[55]=[80,107,25]
    matriz[56]=[108,107,14]
    matriz[57]=[103,107,9]
    matriz[58]=[98,107,9]
    matriz[59]=[95,107,7]
    matriz[60]=[92,107,7]
    matriz[61]=[89,107,12]
    matriz[62]=[84,108,14]
    matriz[63]=[79,108,14]
    
    matriz[64]=[90,90,40]  #este ultimo es la posicion del descanso o afuera

    #inicializador
    def __init__(seft,serial):
        seft.ser=serial
        seft.ser.open()
        time.sleep(5)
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

    def getMover(seft, xi, yi, xf, yf):
        #mover al posicion inicial
        pPos=xi*8+yi;
        seft.getMoverI(pPos)
        #recoger
        seft.getRecoger()
        #mover a la posicion final
        pPosf=xf*8+yf;
        seft.getMoverI(pPosf)
        #poner ficha
        seft.getSoltar()
        #verificamos se comio
        dist=math.fabs(xf-xi)
        if dist==2:
            time.sleep(2)
            xp=int((xf+xi)/2)
            yp=int((yf+yi)/2)
            seft.getMoverM(xp,yp)
            seft.getRecoger()
            time.sleep(2)
            seft.getDescanzar() #descanzar (esperara turno)
            seft.getSoltar()
        else:
            seft.getDescanzar() #descanzar (esperara turno)
        
    def getPuertoArduino(seft):
        sArduino = ser.readline()
        print(aArduino)

