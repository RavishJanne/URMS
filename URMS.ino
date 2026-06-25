#include <ESP32Servo.h>

// Define ESP32 hardware pins
const int trigPin = 5;
const int echoPin = 18;
const int servoPin = 19;

Servo radarServo;
long duration;
int distance;

void setup() {
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  
  Serial.begin(115200); // Bumped up the baud rate for ESP32

  // ESP32Servo requires allocating timers
  ESP32PWM::allocateTimer(0);
  ESP32PWM::allocateTimer(1);
  ESP32PWM::allocateTimer(2);
  ESP32PWM::allocateTimer(3);
  
  // Standard SG90 pulse widths are 500us to 2400us
  radarServo.setPeriodHertz(50); 
  radarServo.attach(servoPin, 500, 2400); 
}

void loop() {
  // Sweep forward
  for (int i = 15; i <= 165; i++) {  
    radarServo.write(i);
    delay(30); 
    distance = calculateDistance();
    
    Serial.print(i);
    Serial.print(",");
    Serial.println(distance);
  }
  
  // Sweep backward
  for (int i = 165; i > 15; i--) {  
    radarServo.write(i);
    delay(30);
    distance = calculateDistance();
    
    Serial.print(i);
    Serial.print(",");
    Serial.println(distance);
  }
}

// Function to trigger sensor and calculate distance
int calculateDistance() { 
  digitalWrite(trigPin, LOW); 
  delayMicroseconds(2);
  
  digitalWrite(trigPin, HIGH); 
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);
  
  // Read echo time in microseconds
  duration = pulseIn(echoPin, HIGH, 30000); // 30ms timeout 
  
  // Speed of sound is ~343 m/s. Formula: (time * 0.0343) / 2
  distance = duration * 0.034 / 2;
  
  if(distance > 40 || distance <= 0) {
    return 40; 
  }
  return distance;
}