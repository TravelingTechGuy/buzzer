#include <Arduino_Modulino.h>

ModulinoBuzzer buzzer;

int duration = 250;

void setup() {
  Serial.begin(115200);
  Modulino.begin();
  buzzer.begin();
  Bridge.provide("playNotes", playNotes);
}

void playNotes(const std::vector<int> notes) {
  for (int note: notes) {
    buzzer.tone(note, duration);
    delay(duration);
    buzzer.tone(0, duration);
    delay(duration); 
  }
}

void loop() {
  delay(2000);
}
