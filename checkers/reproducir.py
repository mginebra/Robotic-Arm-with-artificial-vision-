##IMPORTAR LIBRERIAS 
from pynput.keyboard import Key, Listener
import serial, time

arduino = serial.Serial('COM5' , 9600)



##
posicion = int(input("ingrese nro de posicion subida: "))
final = int(input("ingrese nro de posicion bajada: "))
##arduino.write(b'p')
time.sleep(0.5)
nombre = "levantar"+str(posicion)+".txt"
f = open(nombre)

movimientos = f.readline()
f.close()

indice = 0
lista = movimientos
while(indice<len(lista)):
    
    letra = lista[indice]
    print(str(indice)+" "+letra)

    arduino.write(lista[indice].encode())
    time.sleep(0.030)
    indice = indice + 1

print("fin reproduccion")
#########################################################
##
arduino.write(b'p')
time.sleep(2)
nombre = "bajar"+str(final)+".txt"
f = open(nombre)
movimientos = f.readline()
f.close()

indice = 0
lista = movimientos
while(indice<len(lista)):
    
    letra = lista[indice]
    print(str(indice)+" "+letra)

    arduino.write(lista[indice].encode())
    time.sleep(0.030)
    indice = indice + 1
arduino.write(b'n')  
################################################
time.sleep(1)
nombre = "subir.txt"
f = open(nombre)
movimientos = f.readline()
f.close()

indice = 0
lista = movimientos
while(indice<len(lista)):
    
    letra = lista[indice]
    print(str(indice)+" "+letra)

    arduino.write(lista[indice].encode())
    time.sleep(0.030)
    indice = indice + 1
  
arduino.write(b'p')
time.sleep(1)
arduino.write(b'o')
print("fin reproduccion")
quit()
