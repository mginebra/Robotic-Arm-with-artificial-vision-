// IMPORTAMOS  LIBRERIAS 
#include <Servo.h>

  //DECLARAMOS VARIABLES 
  Servo servo1;            // Servo de base pin 8
  Servo servo2;            //Servo de hombro  pin 9
  Servo servo3;            //Servo de codo pin 10
  Servo servo4;            //servo de pinza pin 11

  int angulo1 = 90 ;             // Empezamos en el centro base
  int angulo2 = 90 ;             // Empezamos en el centro hombro
  int angulo3 = 40 ;             // Empezamos en el centro codo
  int angulo4 = 90 ;            // Empezamos en 20 grados pinza
 
  int salto = 1;           // Controla el salto por movimiento
  char tecla;
//DEFINIMOS LOS PUERTOS
void setup() {
  Serial.begin(9600);
  servo1.attach(8) ;   // Conectar servo1 al pin 8
  servo2.attach(9) ;   // Conectar servo2 al pin 9
  servo3.attach(10) ;  // Conectar servo3 al pin 10
  servo4.attach(11) ;  // Conectar servo4 al pin 11

  servo1.write(angulo1);  //inicializamoes en posicion inicial
  servo2.write(angulo2);
  servo3.write(angulo3);
  servo4.write(angulo4); 
}

void loop() {
  //si existe datos disponibles los leemos
  if (Serial.available()>0){
    
           tecla = Serial.read();  
        
           switch (tecla) {
                case 'd':angulo1 = angulo1 - salto;
                  break;
                case 'a':angulo1 = angulo1 + salto;
                  break;
        
                case 's':angulo2 = angulo2 - salto;
                  break;
                case 'w':angulo2 = angulo2 + salto;
                  break;
        
                case '5':angulo3 = angulo3 - salto; 
                  break;
                case '8':angulo3 = angulo3 + salto;
                  break;
        
                case '6':angulo4 = angulo4 - salto;
                  break;
                case '4':angulo4 = angulo4 + salto;
                  break;
            }

            angulo1 = constrain(angulo1,1,180);
            angulo2 = constrain(angulo2,20,170);
            angulo3 = constrain(angulo3,2,150);
            angulo4 = constrain(angulo4,50,150); 
            
            servo1.write(angulo1); 
            servo2.write(angulo2);
            servo3.write(angulo3);            
            servo4.write(angulo4);

            String datos="[";
            datos.concat(angulo1);
            datos.concat(",");
            datos.concat(angulo2-26);
            datos.concat(",");
            datos.concat(angulo3);
            datos.concat("]");
            //datos.concat(angulo4);
            Serial.println(datos);
    } 
  delay(5); 
}
