import serial
import struct
import time

class MotorController:
    def __init__(self, port, baud_rate):
        self.ser = serial.Serial(port, baud_rate, timeout=1)
        time.sleep(2)  

    def send_command(self, enable, direction, speed, degrees):
        """
        enable:    0 or 1
        direction: 0 = CCW, 1 = CW
        speed:     microsteps per second (uint32)
        degrees:   signed int (relative move)
        """
        cmd = struct.pack(
            "<BBIi",      # little-endian
            enable,       # uint8
            direction,    # uint8
            speed,        # uint32
            degrees       # int32
        )

        self.ser.write(cmd)

    def close(self):
        self.ser.close()

if __name__ == "__main__":
    motor_controller = MotorController("COM5", 921600)
    motor_controller.send_command(1, 1, 30, 90)
    time.sleep(5)
    motor_controller.send_command(1, 0, 30, 90)

    motor_controller.close()
