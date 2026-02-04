import time, math, csv
from __libs.MotorController import MotorController
from __libs.LidarController import LidarController

class RawExtract:
    def __init__(self):
        self.motor_controller = MotorController("COM5", 921600)
        self.lidar_controller = LidarController("COM4")
        raw = self.capture_raw_scan()
        self.save_raw(raw)
        self.lidar_controller.close()
        self.motor_controller.close()

    def capture_raw_scan(self):
        SETTLE_TIME = 0.5
        raw = []

        for i in range(90):
            print(f"Current angle : {i}")
            self.motor_controller.send_command(1, 1, 60, 1)
            time.sleep(SETTLE_TIME)

            scans = self.lidar_controller.scan(rotations=10)
            for la, d in scans:
                raw.append((i, la, d))

        self.motor_controller.send_command(1, 0, 30, 90)
        print(f"Current angle : {0}")
        time.sleep(7)

        for i in range(90):
            print(f"Current angle : {i}")
            self.motor_controller.send_command(1, 0, 60, 1)
            time.sleep(SETTLE_TIME)

            scans = self.lidar_controller.scan(rotations=10)
            for la, d in scans:
                raw.append((-i, la, d))

        self.motor_controller.send_command(1, 1, 30, 90)

        return raw
    
    def save_raw(self, raw, filename="raw_scan.csv"):
        with open(filename, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["platform_deg", "lidar_deg", "distance_mm"])
            w.writerows(raw)
        print(f"[SAVE] {len(raw)} points → {filename}")

if __name__ == "__main__":
    raw_capture = RawExtract()
