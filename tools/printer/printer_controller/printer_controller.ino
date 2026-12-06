// Stereogram slit printer controller (Arduino Uno / Nano).
// Drives the slit stepper (A4988 / TMC2209 in STEP/DIR mode) and the servo shutter.
// Untested starter code: check pins, steps/mm, and servo angles on your hardware first.
//
// Serial protocol, 115200 baud, one command per line, every command answers "OK ..." or "ERR ...":
//   HOME            drive left until the limit switch closes, then set position 0
//   MOVE <mm>       move the slit centre to an absolute position in mm
//   WAIT <ms>       settle time with the shutter closed
//   EXPOSE <ms>     open the shutter for <ms>, then close it
//   POS             report the current position in mm

#include <Servo.h>

const int PIN_STEP = 2;
const int PIN_DIR = 3;
const int PIN_ENABLE = 4;        // LOW = driver enabled
const int PIN_LIMIT = 5;         // limit switch to GND, at the left end of travel
const int PIN_SERVO = 9;

const float STEPS_PER_MM = 400.0;   // 200 steps x 16 microsteps / 8 mm lead (T8 screw)
const float MAX_MM = 300.0;
const unsigned int STEP_US = 150;   // half-period per step; slow and smooth beats fast here
const int SHUTTER_CLOSED = 20;      // servo degrees
const int SHUTTER_OPEN = 95;
const int SERVO_TRAVEL_MS = 250;    // time for the flag to finish moving

Servo shutter;
long positionSteps = 0;

void stepTo(long target) {
    digitalWrite(PIN_DIR, target > positionSteps ? HIGH : LOW);
    while (positionSteps != target) {
        digitalWrite(PIN_STEP, HIGH);
        delayMicroseconds(STEP_US);
        digitalWrite(PIN_STEP, LOW);
        delayMicroseconds(STEP_US);
        positionSteps += target > positionSteps ? 1 : -1;
    }
}

void home() {
    digitalWrite(PIN_DIR, LOW);
    long guard = (long)((MAX_MM + 10.0) * STEPS_PER_MM);
    while (digitalRead(PIN_LIMIT) == HIGH && guard-- > 0) {
        digitalWrite(PIN_STEP, HIGH);
        delayMicroseconds(STEP_US * 2);
        digitalWrite(PIN_STEP, LOW);
        delayMicroseconds(STEP_US * 2);
    }
    positionSteps = 0;
}

void setup() {
    pinMode(PIN_STEP, OUTPUT);
    pinMode(PIN_DIR, OUTPUT);
    pinMode(PIN_ENABLE, OUTPUT);
    pinMode(PIN_LIMIT, INPUT_PULLUP);
    digitalWrite(PIN_ENABLE, LOW);
    shutter.attach(PIN_SERVO);
    shutter.write(SHUTTER_CLOSED);
    Serial.begin(115200);
    Serial.println("READY");
}

void loop() {
    if (!Serial.available()) {
        return;
    }
    String line = Serial.readStringUntil('\n');
    line.trim();
    int space = line.indexOf(' ');
    String cmd = space < 0 ? line : line.substring(0, space);
    String arg = space < 0 ? "" : line.substring(space + 1);
    cmd.toUpperCase();

    if (cmd == "HOME") {
        home();
        Serial.println("OK HOME");
    } else if (cmd == "MOVE") {
        float mm = arg.toFloat();
        if (mm < 0 || mm > MAX_MM) {
            Serial.println("ERR range");
            return;
        }
        stepTo((long)(mm * STEPS_PER_MM + 0.5));
        Serial.print("OK MOVE ");
        Serial.println(positionSteps / STEPS_PER_MM, 3);
    } else if (cmd == "WAIT") {
        delay(arg.toInt());
        Serial.println("OK WAIT");
    } else if (cmd == "EXPOSE") {
        shutter.write(SHUTTER_OPEN);
        delay(SERVO_TRAVEL_MS + arg.toInt());
        shutter.write(SHUTTER_CLOSED);
        delay(SERVO_TRAVEL_MS);
        Serial.println("OK EXPOSE");
    } else if (cmd == "POS") {
        Serial.print("OK POS ");
        Serial.println(positionSteps / STEPS_PER_MM, 3);
    } else if (cmd.length() > 0) {
        Serial.println("ERR unknown");
    }
}
