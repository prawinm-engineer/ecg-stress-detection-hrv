/*
  ECG Signal Acquisition using AD8232
  Board: Arduino Uno
  Purpose: Acquire raw ECG signal for HRV and stress analysis

  NOTE:
  This code only performs signal acquisition.
  Signal processing and stress analysis are done offline in Python.
*/

const int ECG_PIN = A0;      // AD8232 OUTPUT connected to A0
const int LO_PLUS = 10;     // Lead-off detection +
const int LO_MINUS = 11;    // Lead-off detection -

void setup() {
  Serial.begin(9600);

  pinMode(LO_PLUS, INPUT);
  pinMode(LO_MINUS, INPUT);

  Serial.println("ECG acquisition started...");
}

void loop() {

  // Check if leads are disconnected
  if (digitalRead(LO_PLUS) == 1 || digitalRead(LO_MINUS) == 1) {
    Serial.println("Leads disconnected!");
  } 
  else {
    int ecgValue = analogRead(ECG_PIN);
    Serial.println(ecgValue);
  }

  delay(5); // ~200 Hz sampling
}
