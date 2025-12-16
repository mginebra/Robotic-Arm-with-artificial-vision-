# IMPORT LIBRARIES
from pynput.keyboard import Key, Listener
import serial
import time

# ----------------------------
# INITIAL CONFIGURATION
# ----------------------------

# List of recorded movements
lista = []
indice = 0

# Current angles of the robotic arm
pinza = 80
base = 100
altura = 60
alejar = 50

# Initial position when recording begins
valPinza = 0
valBase = 0
valAltura = 0
valAlejar = 0

# State flags
grabar = False
reproducir = False

# Wait before opening serial port
time.sleep(2)

# SET SERIAL COMMUNICATION SPEED AND PORT WITH THE ARDUINO
arduino = serial.Serial('COM6', 115200)

# ----------------------------
# MAIN FUNCTIONS
# ----------------------------

def on_press(key):
    """
    Captures when a key is pressed.
    """
    global indice, lista
    global altura, base, alejar, pinza
    global reproducir, grabar

    try:
        w = format(key)  # Example: "'w'" or "Key.esc"

        # Extract the character if the key is a normal ASCII key
        if len(w) >= 3 and w[0] == "'" and w[-1] == "'":
            letra = w[1]
        else:
            return
    except Exception:
        return

    # Validate and update state according to the pressed key
    enviar = validar(letra)

    # If we need to send the key command to the Arduino
    if enviar:
        arduino.write(letra.encode())
        print(f"Height {altura} Base {base} Distance {alejar} Gripper {pinza}")
        time.sleep(0.020)

        # If recording, save the key pressed
        if grabar and letra not in ('x', 'z'):
            lista.append(letra)

    # If reproduction was activated with 'z', start replaying sequence
    if letra == 'z' and reproducir and lista:
        while reproducir:
            if indice < len(lista):
                letra_rep = lista[indice]
                print(letra_rep)

                # Update angles according to the replayed key
                if letra_rep == 'w' and altura < 170:
                    altura += 2
                elif letra_rep == 's' and altura > 54:
                    altura -= 2
                elif letra_rep == 'a' and base > 9:
                    base -= 2
                elif letra_rep == 'd' and base < 172:
                    base += 2
                elif letra_rep == 'i' and alejar < 160:
                    alejar += 2
                elif letra_rep == 'k' and alejar > 12:
                    alejar -= 2
                elif letra_rep == 'j' and pinza > 78:
                    pinza -= 2
                elif letra_rep == 'l' and pinza < 170:
                    pinza += 2

                # Send the command to Arduino
                arduino.write(letra_rep.encode())
                time.sleep(0.020)

                indice += 1

            else:
                print("RESET MOVEMENT")
                moverInicial()
                indice = 0
                reproducir = False


def on_release(key):
    """
    Captures when a key is released.
    """
    print(f'{key} released')

    if key == Key.esc:
        # Stop listener and close communication
        arduino.close()
        return False


def validar(letra):
    """
    Validates the pressed key and updates the angle values,
    as well as the recording/reproduction flags.
    Returns True if the key must be sent to the Arduino.
    """
    global altura, base, alejar, pinza
    global lista
    global valPinza, valBase, valAltura, valAlejar
    global grabar, reproducir

    enviar = False

    # Manual arm control
    if letra == 'w' and altura < 170:
        altura += 2
        enviar = True
    elif letra == 's' and altura > 54:
        altura -= 2
        enviar = True
    elif letra == 'a' and base > 9:
        base -= 2
        enviar = True
    elif letra == 'd' and base < 172:
        base += 2
        enviar = True
    elif letra == 'i' and alejar < 160:
        alejar += 2
        enviar = True
    elif letra == 'k' and alejar > 12:
        alejar -= 2
        enviar = True
    elif letra == 'j' and pinza > 78:
        pinza -= 2
        enviar = True
    elif letra == 'l' and pinza < 170:
        pinza += 2
        enviar = True

    # Start recording
    elif letra == 'x' and not grabar and not reproducir:
        lista = []
        # Store initial position
        valPinza = pinza
        valAlejar = alejar
        valAltura = altura
        valBase = base
        grabar = True
        print("START RECORDING")
        enviar = False

    # Stop recording
    elif letra == 'x' and grabar:
        grabar = False
        print("STOP RECORDING")
        enviar = False

    # Start playback
    elif letra == 'z' and not reproducir and not grabar:
        reproducir = True
        print("START PLAYBACK")
        moverInicial()
        enviar = False

    # Stop playback
    elif letra == 'z' and reproducir:
        reproducir = False
        print("STOP PLAYBACK")
        enviar = False

    else:
        enviar = False

    return enviar


def moverInicial():
    """
    Moves the robotic arm back to the position where the recording started.
    """
    global altura, base, alejar, pinza
    global valPinza, valBase, valAltura, valAlejar

    # Gripper
    while pinza < valPinza:
        letra = 'l'
        pinza += 2
        arduino.write(letra.encode())
        time.sleep(0.020)

    while pinza > valPinza:
        letra = 'j'
        pinza -= 2
        arduino.write(letra.encode())
        time.sleep(0.020)

    # Base
    while base < valBase:
        letra = 'd'
        base += 2
        arduino.write(letra.encode())
        time.sleep(0.020)

    while base > valBase:
        letra = 'a'
        base -= 2
        arduino.write(letra.encode())
        time.sleep(0.020)

    # Distance (alejar)
    while alejar < valAlejar:
        letra = 'i'
        alejar += 2
        arduino.write(letra.encode())
        time.sleep(0.020)

    while alejar > valAlejar:
        letra = 'k'
        alejar -= 2
        arduino.write(letra.encode())
        time.sleep(0.020)

    # Height
    while altura < valAltura:
        letra = 'w'
        altura += 2
        arduino.write(letra.encode())
        time.sleep(0.020)

    while altura > valAltura:
        letra = 's'
        altura -= 2
        arduino.write(letra.encode())
        time.sleep(0.020)

    print("Initial position restored")


# ----------------------------
# MAIN PROGRAM ENTRY POINT
# ----------------------------

if __name__ == "__main__":
    with Listener(
        on_press=on_press,
        on_release=on_release
    ) as listener:
        listener.join()
