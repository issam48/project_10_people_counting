/*
 * Project 10: People Counting LED Control
 * 
 * This Arduino code receives serial commands from Python:
 * - '1' = Turn ON LED (people detected, count > 0)
 * - '0' = Turn OFF LED (no people detected, count = 0)
 */

const int LED_PIN = 13;  // LED connected to pin 13

void setup() {
  // Initialize serial communication at 9600 baud
  Serial.begin(9600);
  
  // Set LED pin as output
  pinMode(LED_PIN, OUTPUT);
  
  // Initialize LED as OFF
  digitalWrite(LED_PIN, LOW);
  
  // Wait for serial connection
  while (!Serial) {
    ; // Wait for serial port to connect
  }
  
  Serial.println("Arduino ready for people counting!");
}

void loop() {
  // Check if data is available from Python
  if (Serial.available() > 0) {
    char command = Serial.read();
    
    if (command == '1') {
      // Turn ON LED when people are detected
      digitalWrite(LED_PIN, HIGH);
      Serial.println("LED ON - People detected!");
    }
    else if (command == '0') {
      // Turn OFF LED when no people
      digitalWrite(LED_PIN, LOW);
      Serial.println("LED OFF - No people");
    }
    
    // Clear any remaining bytes in buffer
    while (Serial.available() > 0) {
      Serial.read();
    }
  }
  
  // Small delay
  delay(10);
}

