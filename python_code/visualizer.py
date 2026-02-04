import open3d as o3d
import numpy as np

XYZ_FILE = "./visualisation/input/raw_scan.xyz"

def load_xyz(path):
    points = []
    with open(path, 'r') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) != 3:
                continue
            points.append([float(p) for p in parts])
    return np.array(points)

def main():
    points = load_xyz(XYZ_FILE)
    print(f"[INFO] Loaded {len(points)} points")

    pc = o3d.geometry.PointCloud()
    pc.points = o3d.utility.Vector3dVector(points)

    z_vals = points[:, 2]
    z_min, z_max = z_vals.min(), z_vals.max()
    colors = (z_vals - z_min) / (z_max - z_min) 
    colors = np.stack([colors, colors, colors], axis=1)
    pc.colors = o3d.utility.Vector3dVector(colors)

    o3d.visualization.draw_geometries(
        [pc],
        window_name="XYZ Point Cloud (Height Colored)",
        width=1000,
        height=800
    )

if __name__ == "__main__":
    main()
