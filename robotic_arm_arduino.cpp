#include <Servo.h>

// DEFINE THE SERVOS TO BE USED
Servo servoBase;
Servo servoAlejar;
Servo servoAltura;
Servo servoPinza;

// DEFINE THE PINS USED TO CONTROL THE SERVOS
const int pinBase   = 4;   // base rotation
const int pinAlejar = 7;   // forward/backward movement
const int pinAltura = 9;   // vertical movement (height)
const int pinPinza  = 12;  // gripper

// INITIAL ANGLE VALUES FOR EACH SERVO
int baseAngle   = 100;  // min 15, max 170
int alturaAngle = 60;
int alejarAngle = 50;
int pinzaAngle  = 80;

// VARIABLE WHERE SERIAL INPUT IS STORED
char a = 0;

// MAIN INITIALIZATION FUNCTION
void setup() {

  // SERIAL COMMUNICATION SPEED
  Serial.begin(115200);

  // ATTACH SERVOS TO THEIR CORRESPONDING PINS
  servoBase.attach(pinBase);
  servoAlejar.attach(pinAlejar);
  servoAltura.attach(pinAltura);
  servoPinza.attach(pinPinza);

  // MOVE THE SERVOS TO THEIR INITIAL POSITIONS
  servoBase.write(baseAngle);
  servoAlejar.write(alejarAngle);
  servoAltura.write(alturaAngle);
  servoPinza.write(pinzaAngle);
}

// MAIN LOOP – RUNS FOREVER
void loop() {

  // CHECK IF THERE IS DATA AVAILABLE ON THE SERIAL PORT
  if (Serial.available()) {

    // READ THE INCOMING CHARACTER
    a = Serial.read();

    // PROCESS THE CHARACTER AND CONTROL THE SERVOS
    if (a == 'a') {                       // rotate base left
      if (baseAngle > 9) {
        baseAngle -= 2;
        servoBase.write(baseAngle);
      }
    }
    else if (a == 'd') {                  // rotate base right
      if (baseAngle < 172) {
        baseAngle += 2;
        servoBase.write(baseAngle);
      }
    }
    else if (a == 'w') {                  // increase height
      if (alturaAngle < 170) {
        alturaAngle += 2;
        servoAltura.write(alturaAngle);
      }
    }
    else if (a == 's') {                  // decrease height
      if (alturaAngle > 54) {
        alturaAngle -= 2;
        servoAltura.write(alturaAngle);
      }
    }
    else if (a == 'i') {                  // move forward
      if (alejarAngle < 160) {
        alejarAngle += 2;
        servoAlejar.write(alejarAngle);
      }
    }
    else if (a == 'k') {                  // move backward
      if (alejarAngle > 12) {
        alejarAngle -= 2;
        servoAlejar.write(alejarAngle);
      }
    }
    else if (a == 'l') {                  // close gripper
      if (pinzaAngle < 170) {
        pinzaAngle += 2;
        servoPinza.write(pinzaAngle);
      }
    }
    else if (a == 'j') {                  // open gripper
      if (pinzaAngle > 78) {
        pinzaAngle -= 2;
        servoPinza.write(pinzaAngle);
      }
    }

    // PRINT CURRENT SERVO ANGLES
    Serial.print("Base: ");
    Serial.print(baseAngle);
    Serial.print("  Height: ");
    Serial.print(alturaAngle);
    Serial.print("  Forward/Backward: ");
    Serial.print(alejarAngle);
    Serial.print("  Gripper: ");
    Serial.println(pinzaAngle);

    delay(20);
  }
}
