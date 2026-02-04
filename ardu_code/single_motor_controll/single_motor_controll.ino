#include <Arduino.h>

const uint8_t EN_PIN   = 8;
const uint8_t STEP_PIN = 2;
const uint8_t DIR_PIN  = 5;

const size_t CMD_LEN = 10;  // 1 byte enable, 1 byte direction, 4 bytes steps, 4 bytes delay

void setup() {
    pinMode(EN_PIN, OUTPUT);
    digitalWrite(EN_PIN, LOW);  // enable driver

    pinMode(STEP_PIN, OUTPUT);
    pinMode(DIR_PIN, OUTPUT);

    Serial.begin(921600);
}

uint32_t readUint32LE(const uint8_t* buffer, uint8_t offset) {
    return  (uint32_t)buffer[offset] |
           ((uint32_t)buffer[offset + 1] << 8) |
           ((uint32_t)buffer[offset + 2] << 16) |
           ((uint32_t)buffer[offset + 3] << 24);
}

void loop() {
    if (Serial.available() >= CMD_LEN) {
        uint8_t buf[CMD_LEN];
        Serial.readBytes(buf, CMD_LEN);

        bool en  = buf[0];
        bool dir = buf[1];
        uint32_t steps   = readUint32LE(buf, 2);
        uint32_t delayUs = readUint32LE(buf, 6);

        if (!en) {
            digitalWrite(EN_PIN, HIGH); // disable
            return;
        } else {
            digitalWrite(EN_PIN, LOW);  // enable
        }

        digitalWrite(DIR_PIN, dir ? LOW : HIGH);

        for (uint32_t i = 0; i < steps; i++) {
            digitalWrite(STEP_PIN, HIGH);
            delayMicroseconds(delayUs);
            digitalWrite(STEP_PIN, LOW);
            delayMicroseconds(delayUs);
        }
    }
}
