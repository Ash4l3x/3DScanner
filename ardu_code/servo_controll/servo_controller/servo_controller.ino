#include <Arduino.h>
#include <Servo.h>

const uint8_t SERVO_PIN = 9;

const size_t CMD_LEN = 10;

Servo servo;

float currentAngle = 90.0f;     // start centered
float targetAngle  = 90.0f;
float moveSpeed    = 30.0f;     // degrees per second

unsigned long lastUpdate = 0;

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
    Serial.begin(921600);

    servo.attach(SERVO_PIN);
    servo.write(currentAngle);

    lastUpdate = millis();
}

void loop() {
    unsigned long now = millis();
    float dt = (now - lastUpdate) / 1000.0f;
    lastUpdate = now;

    float maxStep = moveSpeed * dt;

    if (abs(targetAngle - currentAngle) > maxStep) {
        currentAngle += (targetAngle > currentAngle ? maxStep : -maxStep);
    } else {
        currentAngle = targetAngle;
    }

    servo.write(currentAngle);

    if (Serial.available() < CMD_LEN)
        return;

    uint8_t buf[CMD_LEN];
    Serial.readBytes(buf, CMD_LEN);

    uint8_t enable    = buf[0];
    uint8_t direction = buf[1];
    uint32_t speed    = readU32LE(buf, 2);   
    int32_t degrees   = readI32LE(buf, 6); 

    if (!enable) {
        servo.detach();
        return;
    }

    if (!servo.attached())
        servo.attach(SERVO_PIN);

    moveSpeed = constrain(speed, 1, 300);

    float delta = degrees;
    if (!direction)
        delta = -delta;

    targetAngle = constrain(currentAngle + delta, 0, 180);
}

