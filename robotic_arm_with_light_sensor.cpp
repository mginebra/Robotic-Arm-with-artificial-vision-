#include <Servo.h>

// DEFINE THE SERVOS TO BE USED
Servo servoBase;
Servo servoAlejar;
Servo servoAltura;
Servo servoPinza;

// DEFINE THE PINS USED TO CONTROL THE SERVOS
int pinBase   = 4;   // base
int pinAlejar = 7;   // forward/backward movement
int pinAltura = 9;   // vertical movement (height)
int pinPinza  = 12;  // gripper

// INITIAL ANGLE VALUES FOR EACH SERVO
int pinza  = 80;
int base   = 100;  // min 15, max 170
int altura = 60;
int alejar = 50;

// (Currently unused) variables – could be used for future features
int a1, b1, c1, d1 = 0;
int a2, b2, c2, d2 = 0;
int a3, b3, c3, d3 = 0;
int a4, b4, c4, d4 = 0;

int a   = 0;
int izq = 0;  // left sensor
int der = 0;  // right sensor
int arr = 0;  // upper sensor
int abj = 0;  // lower sensor

void setup() {
  // Setup code, runs once
  Serial.begin(115200);

  // Attach servos to their corresponding pins
  servoBase.attach(pinBase);
  servoAlejar.attach(pinAlejar);
  servoAltura.attach(pinAltura);
  servoPinza.attach(pinPinza);

  // Move servos to their initial angles
  servoBase.write(base);
  servoAlejar.write(alejar);
  servoAltura.write(altura);
  servoPinza.write(pinza);
}

void loop() {
  // Read light sensor values (or analog inputs)
  izq = analogRead(0);  // left
  Serial.print("left: ");
  Serial.print(izq);

  arr = analogRead(1);  // up
  Serial.print("  up: ");
  Serial.print(arr);

  der = analogRead(2);  // right
  Serial.print("  right: ");
  Serial.print(der);

  abj = analogRead(3);  // down
  Serial.print("  down: ");
  Serial.println(abj);

  // MOVING TOWARDS THE LIGHT (vertical adjustment)
  if (abs(arr - abj) > 50) {
    if (abj > 800) {
      // tilt height upwards
      if (altura > 54) {
        altura = altura - 2;
        servoAltura.write(altura);
      }
    } else if (arr > 800) {
      // tilt height downwards
      if (altura < 165) {
        altura = altura + 2;
        servoAltura.write(altura);
      }
    }
  }

  // MOVING TOWARDS THE LIGHT (horizontal rotation)
  if (abs(izq - der) > 250) {
    if (izq > 500) {
      // rotate base to the right
      if (base > 20) {
        base = base - 2;
        servoBase.write(base);
      }
    } else if (der > 500) {
      // rotate base to the left
      if (base < 160) {
        base = base + 2;
        servoBase.write(base);
      }
    }
  }

  // CONTROL FOR FORWARD/BACKWARD MOVEMENT BASED ON LIGHT BALANCE
  if ( (izq + der > 1200) && (arr + abj > 1600) &&
       (abs(izq - der) < 200) && (abs(arr - abj) < 350) ) {
    // move arm away from the light
    if (alejar > 12) {
      alejar = alejar - 2;
      servoAlejar.write(alejar);
    }
  }
  else if ( (izq + der < 1500) && (arr + abj < 1700) &&
            (abs(izq - der) < 200) && (abs(arr - abj) < 350) ) {
    // move arm closer to the light
    if (alejar < 140) {
      alejar = alejar + 2;
      servoAlejar.write(alejar);
    }
  }

  // DEBUG: PRINT SENSOR SUMS
  Serial.print("sum left+right: ");
  Serial.print(izq + der);
  Serial.print("  sum up+down: ");
  Serial.print(arr + abj);

  delay(100);

  // DEBUG: PRINT CURRENT SERVO ANGLES
  Serial.print("  base: ");
  Serial.print(base);
  Serial.print("  height: ");
  Serial.print(altura);
  Serial.print("  forward/backward: ");
  Serial.print(alejar);
  Serial.print("  gripper: ");
  Serial.println(pinza);
}
