import cControlBrazo
import serial, time
import os

def menu():
    os.system('clear') # NOTA para windows tienes que cambiar clear por cls
    print ("Selecciona una opción")
    print ("\t1 - recoger")
    print ("\t2 - soltar")
    print ("\t3 - mover")
    print ("\t9 - salir")


#-------------------------
ser = serial.Serial()
ser.port = "COM4"
ser.baudrate = 9600
#-------------------------
control=cControlBrazo.control_brazo(ser)

while True:
    menu()

    opcionMenu = input("inserta numero >> ")
    if opcionMenu=="1":
    	print ("")
    	control.getRecoger()
    elif opcionMenu=="2":
    	print ("")
    	control.getSoltar()
    elif opcionMenu=="3":
    	print ("")
    	x1 = int(input("ingrese xi: "))
    	y1 = int(input("ingrese xi: "))
    	x2 = int(input("ingrese xi: "))
    	y2 = int(input("ingrese xi: "))
    	control.getMover(x1,y1,x2,y2)
    elif opcionMenu=="9":
    	break
    else:
    	print ("")
    	input("No has pulsado ninguna opción correcta...\npulsa una tecla para continuar")




"""#-------------------main----------------
ser = serial.Serial()
ser.port = "COM14"
ser.baudrate = 9600
#----------------------
control=control_brazo(ser)

#control.getRecoger()
#time.sleep(1)

#control.getMoverI(2)
#time.sleep(1)

#control.getMoverI(9)
#time.sleep(1)

#control.getMoverM(0,2)
time.sleep(1)
#control.getDescanzar()
control.getMover(4,5,2,3)
#control.getMover(3,2,2,3)
#-----------------------------"""
