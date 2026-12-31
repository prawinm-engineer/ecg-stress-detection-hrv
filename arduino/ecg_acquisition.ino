const unsigned long periodUs = 5000;
unsigned long nextSample;
unsigned long sequence = 0;

void setup() {
  pinMode(10, INPUT);
  pinMode(11, INPUT);
  Serial.begin(115200);
  nextSample = micros();
}

void loop() {
  unsigned long now = micros();
  if ((long)(now - nextSample) < 0) return;
  if (now - nextSample >= periodUs) {
    Serial.println("OVERRUN");
    nextSample = now + periodUs;
    return;
  }
  nextSample += periodUs;
  int sample = (digitalRead(10) || digitalRead(11)) ? -1 : analogRead(A0);
  Serial.print(sequence++);
  Serial.print(',');
  Serial.println(sample);
}
