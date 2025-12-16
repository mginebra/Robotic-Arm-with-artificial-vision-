##IMPORTAR LIBRERIAS 
from pynput.keyboard import Key, Listener
import serial, time

arduino = serial.Serial('COM5' , 9600)

##
posicion = int(input("ingrese nro de posicion: "))
arduino.write(b'p')
strpasos=""
grabar=False

def guardartxt():
    print(strpasos)
    print(posicion)
    ##guarda archivo pasos
    nombre = "bajar"+str(posicion)+".txt"
    print(nombre)
    f=open(nombre,"w")
    #f.write(val_iniciales)
    f.write(strpasos)
    f.close()
    print("termino")
    quit()


def on_press(key):
    global strpasos
    global grabar
    w = format(key)
    letra = w[1].encode()
    ##VALIDA SI LA TECLA PULSADA ES 'Z' LA CUAL DARA INICIO A LA REPRODUCCION AUTOMATICA DE LOS MOVIMIENTOS       
    if(w[1]=='t'):#termina grabacion
        print("fin grabacion")
        guardartxt()
    elif(w[1]=='e'):
        print("inicio")
        grabar = True
    if(grabar):
        print("grabando")
        strpasos=strpasos+w[1]
    arduino.write(letra)


##ESTABLECE LA VELOCIDAD DE COMUNICACION CON EL ARDUINO ASI COMO EL PUERTO EN EL QUE SE ENCUENTRA.

with Listener(
        on_press=on_press,
        ) as listener:
    listener.join()
