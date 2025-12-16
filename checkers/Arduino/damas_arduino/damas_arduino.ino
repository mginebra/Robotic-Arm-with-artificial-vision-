// IMPORTAMOS  LIBRERIAS 
#include <Servo.h>
  int timeMov=25;
  //DECLARAMOS VARIABLES 
  Servo servo1;            // Servo de base pin 8
  Servo servo2;            //Servo de hombro  pin 9
  Servo servo3;            //Servo de codo pin 10
  Servo servo4;            //servo de pinza pin 11

  double angulo1 = 90 ;             // Empezamos en el centro base
  double angulo2 = 90 ;             // Empezamos en el centro hombro
  double angulo3 = 40 ;             // Empezamos en el centro codo
  double angulo4 = 90 ;            // Empezamos en 20 grados pinza

  int gOpenPinza=10;                //grado de abertura de la pinza
  int salto = 1;                    // Controla el salto por movimiento
  double pos_final[3]={100,104,3};  // punto de movimiento final
  double calculoM[2];               // calculo de movida positiva o negativa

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
}
//------------------------------------lectura de puerto------------------------------
void serialEvent() {
    pos_final[0]=Serial.readStringUntil(':').toInt();
    pos_final[1]=Serial.readStringUntil(';').toInt();
    pos_final[2]=Serial.readStringUntil('*').toInt();
    int opcion =Serial.readStringUntil('#').toInt();
    
    switch (opcion) {
        case 1: recoger();
          break;
          
        case 2: poner();
          break;
          
        case 3: MoverAuto(pos_final);
          break;
    }
    Serial.println(""+String(angulo1)+";"+String(angulo2)+";"+String(angulo3)+";"+String(angulo4));
    delay(100);
}
//--------------------------------------mover ficha----------------------------------
void MoverAuto(double pos_final[])
{
    // optenemos detalles de movimiento para cada servo
    CalculoMov(angulo1, pos_final[0]);
    double n_Mov1=calculoM[0];
    double Direc1=calculoM[1];
    CalculoMov(angulo2, pos_final[1]);
    double n_Mov2=calculoM[0];
    double Direc2=calculoM[1];
    CalculoMov(angulo3, pos_final[2]);
    double n_Mov3=calculoM[0];
    double Direc3=calculoM[1];

    double mayor3=mayorde3(n_Mov1,n_Mov2,n_Mov3);

    //ejecutamos el movimiento
    for(int i=1;i<=mayor3;i++)
     {
        //-----servo1-------
        if(n_Mov1>=i)
            angulo1=angulo1+(salto*Direc1);
        servo1.write(angulo1); 
        //-----servo2-------
        if(n_Mov2>=i)
            angulo2=angulo2+(salto*Direc2);
        servo2.write(angulo2); 
        //-----servo3-------
        if(n_Mov3>=i)
            angulo3=angulo3+(salto*Direc3);
        servo3.write(angulo3);
       // Serial.println("estamos en: "+String(angulo1)+";"+String(angulo2)+";"+String(angulo3)+";"+String(angulo4));
        delay(timeMov); 
     }
}
// calculo de movimiento
void CalculoMov(double v_inicial, double v_final)
{
      calculoM[0] = abs(v_final-v_inicial);   //angulo de diferencia    
      
      if(v_final>=v_inicial)      //giro positivo
          calculoM[1]= 1;
      else
          calculoM[1]= -1;        //giro negativo
}

//mayor de tres numeros
double mayorde3(int a, int b, int c)
{
  double solmayor=a;
  if(b>=solmayor)
      solmayor=b;
  //--------
  if(c>=solmayor)
      solmayor=c;
  //Serial.println("mayor de tres "+String(solmayor));
  return solmayor;
}
//------------------------------------modulo recoger ficha---------------------------
void recoger()
{
    //abrimos la pinza 
    angulo4=90;     //---------aqui se indica el angulo abierto 
    servo4.write(angulo4);

    //  bajamos el brazo
    for(int i=0;i<30;i++)
    {
        angulo2 = angulo2 + salto ;
        servo2.write(angulo2);
        delay(timeMov);
    }
    
    //  recogemos la ficha
    for(int i=0;i<gOpenPinza;i++)
    {
        angulo4 = angulo4 - salto ;
        servo4.write(angulo4);
        delay(timeMov);
    }

    //levantamos el brazo
    for(int i=0;i<30;i++)
    {
        angulo2 = angulo2 - salto ;
        servo2.write(angulo2);
        delay(timeMov);
    }
    
}
//------------------------------------modulo poner ficha---------------------------
void poner()
{
    //  bajamos el brazo
    for(int i=0;i<30;i++)
    {
        angulo2 = angulo2 + salto ;
        servo2.write(angulo2);
        delay(timeMov);
    }
    
    //  soltamos la ficha
    for(int i=0;i<gOpenPinza;i++)
    {
        angulo4 = angulo4 + salto ;
        servo4.write(angulo4);
        delay(timeMov);
    }

    //levantamos el brazo
    for(int i=0;i<30;i++)
    {
        angulo2 = angulo2 - salto ;
        servo2.write(angulo2);
        delay(timeMov);
    }
    
}
