import serial
import time

class LidarController:
    STOP  = bytes([0xA5, 0x25])
    RESET = bytes([0xA5, 0x40])
    SCAN  = bytes([0xA5, 0x20])
    GET_HEALTH = bytes([0xA5, 0x52])
    HEALTH_OK_DESCRIPTOR = bytes([0xA5, 0x5A, 0x03, 0x00, 0x00, 0x00, 0x06])

    def __init__(self, port="COM4", baudrate=115200):
        self.ser = serial.Serial(port, baudrate, timeout=1)
        self.ser.dtr = False
        time.sleep(0.5)
        if not self.get_health():
            self.reset()
        self.ser.dtr = False
        time.sleep(2)

    def reset(self):
        print("[LIDAR] reset")
        self.ser.write(self.RESET)
        time.sleep(2)
        self.ser.reset_input_buffer()

    def get_health(self):
        self.ser.reset_input_buffer()
        self.ser.write(self.GET_HEALTH)
        return self.ser.read(7) == self.HEALTH_OK_DESCRIPTOR

    def scan(self, rotations=1, max_packets=6000):
        print("[LIDAR] scan start")
        self.ser.reset_input_buffer()
        self.ser.write(self.SCAN)
        self.ser.read(7)  # descriptor

        points = []
        start_count = 0
        packets = 0

        while start_count < rotations and packets < max_packets:
            data = self.ser.read(5)
            if len(data) != 5:
                continue

            b0, b1, b2, b3, b4 = data

            s  = b0 & 0x01
            s_ = (b0 >> 1) & 0x01
            if s_ != (s ^ 1):
                continue

            angle = ((b2 << 7) | (b1 >> 1)) / 64.0
            distance = ((b4 << 8) | b3) / 4.0
            if distance == 0.0:
                pass
            else:
                points.append((angle, distance))
                packets += 1

            if s == 1:
                start_count += 1

        self.ser.write(self.STOP)
        time.sleep(0.2)

        print(f"[LIDAR] scan done → {len(points)} points")
        return points

    def close(self):
        self.ser.dtr = True
        self.ser.close()
