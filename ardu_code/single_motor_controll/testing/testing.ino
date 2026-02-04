#include <Arduino.h>
#include <AccelStepper.h>

// ---------------- Pins ----------------
const uint8_t EN_PIN   = 8;
const uint8_t STEP_PIN = 2;
const uint8_t DIR_PIN  = 5;

// -------------- Motor config ----------
const float MOTOR_STEPS_PER_REV = 200.0;
const float MICROSTEPPING       = 16.0;
const float STEPS_PER_REV       = MOTOR_STEPS_PER_REV * MICROSTEPPING;

// -------------- Protocol --------------
const size_t CMD_LEN = 10;

// AccelStepper (STEP + DIR)
AccelStepper stepper(AccelStepper::DRIVER, STEP_PIN, DIR_PIN);

// -------- Little-endian helpers -------
uint32_t readU32LE(const uint8_t* b, uint8_t o) {
    return  (uint32_t)b[o] |
           ((uint32_t)b[o + 1] << 8) |
           ((uint32_t)b[o + 2] << 16) |
           ((uint32_t)b[o + 3] << 24);
}

int32_t readI32LE(const uint8_t* b, uint8_t o) {
    return (int32_t)readU32LE(b, o);
}

void setup() {
    pinMode(EN_PIN, OUTPUT);
    digitalWrite(EN_PIN, HIGH); // disabled

    Serial.begin(921600);

    stepper.setAcceleration(3000); // fixed accel
}

void loop() {
    stepper.run();

    if (Serial.available() < CMD_LEN)
        return;

    uint8_t buf[CMD_LEN];
    Serial.readBytes(buf, CMD_LEN);

    uint8_t enable    = buf[0];
    uint8_t direction = buf[1];
    uint32_t speed    = readU32LE(buf, 2);
    int32_t degrees   = readI32LE(buf, 6);

    // Enable / disable
    if (!enable) {
        digitalWrite(EN_PIN, HIGH);
        stepper.stop();
        return;
    }
    digitalWrite(EN_PIN, LOW);

    // Set speed (microsteps/sec)
    stepper.setMaxSpeed(speed);
    stepper.setSpeed(direction ? speed : -(int32_t)speed);

    // Degrees → microsteps
    long steps = (long)((degrees * STEPS_PER_REV) / 360.0f);

    // Apply direction bit
    if (!direction)
        steps = -steps;

    stepper.move(steps);
}
