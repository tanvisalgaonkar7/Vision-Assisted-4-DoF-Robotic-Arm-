  #include <Wire.h>
#include <Adafruit_PWMServoDriver.h>

Adafruit_PWMServoDriver pwm = Adafruit_PWMServoDriver();

#define SERVOMIN 170  
#define SERVOMAX 410 

int currBase = 90, currShoulder = 40, currElbow = 130;
int gripFixed = 25; // Your safe open angle from the photo

void setAngle(int ch, int ang) {
  int pulse = map(ang, 0, 180, SERVOMIN, SERVOMAX);
  pwm.setPWM(ch, 0, pulse);
}

void smoothMove(int ch, int startAng, int endAng, int speedDelay) {
  if (startAng < endAng) {
    for (int i = startAng; i <= endAng; i++) {
      setAngle(ch, i);
      delay(speedDelay); 
    }
  } else {
    for (int i = startAng; i >= endAng; i--) {
      setAngle(ch, i);
      delay(speedDelay);
    }
  }
}

void setup() {
  Serial.begin(9600);
  pwm.begin();
  pwm.setPWMFreq(60);
  
  // Initialize to Home
  setAngle(0, 90); 
  setAngle(1, 40);
  setAngle(2, 130);
  setAngle(3, gripFixed);
  Serial.println("Ready");
}

void loop() {
  if (Serial.available() > 0) {
    char color = Serial.read(); 
    
    int dropBase = 90; 
    if (color == 'G') dropBase = 50;  
    if (color == 'R') dropBase = 90;  
    if (color == 'B') dropBase = 130; 

    if (color == 'R' || color == 'G' || color == 'B') {
      
      // 1. EXTEND TO BIN LINE
      smoothMove(1, currShoulder, 85, 15); currShoulder = 85; 
      delay(200); 
      smoothMove(2, currElbow, 65, 15); currElbow = 65;
      delay(500);

      // 2. ROTATE TO BIN
      smoothMove(0, currBase, dropBase, 12); currBase = dropBase;
      delay(500);
      
      // 3. RETURN HOME (Tuck back first to avoid hitting bins)
      smoothMove(2, currElbow, 130, 15); currElbow = 130;
      delay(200);
      smoothMove(1, currShoulder, 40, 15); currShoulder = 40;
      smoothMove(0, currBase, 90, 12); currBase = 90;
      
      Serial.println("Cycle Complete");
    }
  }
}
