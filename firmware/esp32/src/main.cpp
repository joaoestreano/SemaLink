#include <Arduino.h>

// Initial firmware placeholder.
// Traffic state machine and communication modules will be implemented in
// dedicated source files after the pin map and protocol are specified.

void setup() {
  Serial.begin(115200);
  Serial.println("SemaLink ESP32 boot");
}

void loop() {
  // Keep the main loop non-blocking.
  // Do not add long delay() calls to the eventual control loop.
}
