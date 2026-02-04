import csv
import numpy as np
import math

RAW_CSV_INPUT = "./input/raw_scan_2.csv"
OUT_XYZ = "./output/raw_scan_2.xyz"
MIN_DISTANCE_MM = 100

PLATFORM_COLUMNS = 180 

def normalize_platform(platform_deg):
    idx = int(round(platform_deg + 90))
    return idx

def build_up_data_structure():
    data = {i: {} for i in range(PLATFORM_COLUMNS)}
    list_of_lidar_degrees= set()
    index_to_lidar_degree = {}
    lidar_degree_to_index = {}

    with open(RAW_CSV_INPUT, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            platform_deg = float(row['platform_deg'])
            lidar_deg = float(row['lidar_deg'])
            distance = float(row['distance_mm'])
            if distance < MIN_DISTANCE_MM:
                pass
            else:
                platform_degree = normalize_platform(platform_deg)
                list_of_lidar_degrees.add(lidar_deg)
                data[platform_degree][lidar_deg] = distance
    
    with open(f"./example.json", "w") as file:
        import json
        file.write(json.dumps(data, indent=1))
        file.close()

    
    
    list_of_lidar_degrees_ordered = sorted(list_of_lidar_degrees)
    for i in range(len(list_of_lidar_degrees_ordered)):
        index_to_lidar_degree[i] = list_of_lidar_degrees_ordered[i]
        lidar_degree_to_index[list_of_lidar_degrees_ordered[i]] = i

    with open(f"./example2.json", "w") as file:
        import json
        file.write(json.dumps(index_to_lidar_degree, indent=1))
        file.close()

    with open(f"./example3.json", "w") as file:
        import json
        file.write(json.dumps(lidar_degree_to_index, indent=1))
        file.close()

    return data, index_to_lidar_degree, lidar_degree_to_index

def build_scan_matrix():
    data, index_to_lidar_degree, lidar_degree_to_index = build_up_data_structure()
    lidar_rows_count = len(index_to_lidar_degree)

    scan_matrix = np.full((lidar_rows_count, PLATFORM_COLUMNS), np.nan, dtype=float)

    for p_idx in range(PLATFORM_COLUMNS):
        platform_data = data.get(p_idx, {})
        for lidar_deg, distance in platform_data.items():
            l_idx = lidar_degree_to_index.get(lidar_deg)
            if l_idx is not None:
                scan_matrix[l_idx, p_idx] = distance
                
    print(f"[INFO] Built scan matrix: {scan_matrix.shape}")
    return scan_matrix.T, lidar_rows_count, index_to_lidar_degree

def write_xyz(scan_matrix, lidar_rows_count, index_to_lidar_degree):
    point_count = 0
    with open(OUT_XYZ, 'w') as f:
        for p_idx in range(lidar_rows_count):
            tilt_rad = math.radians(index_to_lidar_degree[p_idx] - 90)
            for l_idx in range(PLATFORM_COLUMNS):
                distance = scan_matrix[l_idx, p_idx]
                if np.isnan(distance):
                    continue

                # Convert mm to meters
                distance_m = distance / 1000.0

                rot_rad = math.radians(l_idx)

                x_local = distance_m * math.cos(tilt_rad)
                y_local = 0
                z_local = distance_m * math.sin(tilt_rad)

                x = x_local * math.cos(rot_rad) - y_local * math.sin(rot_rad)
                y = x_local * math.sin(rot_rad) + y_local * math.cos(rot_rad)
                z = z_local

                f.write(f"{x:.3f} {y:.3f} {z:.3f}\n")
                point_count += 1
    print(f"[DONE] Wrote {point_count} points to {OUT_XYZ}")

if __name__ == "__main__":
    scan_matrix, lidar_rows_count, index_to_lidar_degree = build_scan_matrix()
    write_xyz(scan_matrix, lidar_rows_count, index_to_lidar_degree)