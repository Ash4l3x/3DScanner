import open3d as o3d
import numpy as np

XYZ_FILE = "./output/raw_scan_2.xyz"
MESH_OUTPUT = "./mesh_out/mesh_2.ply"

def load_xyz(path):
    pts = []
    with open(path, 'r') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) != 3:
                continue
            pts.append([float(p) for p in parts])
    return np.array(pts)

points = load_xyz(XYZ_FILE)
print(f"[INFO] Loaded {len(points)} points")

pcd = o3d.geometry.PointCloud()
pcd.points = o3d.utility.Vector3dVector(points)

# Calculate average distance between points
distances = pcd.compute_nearest_neighbor_distance()
avg_dist = np.mean(distances)
print(f"[INFO] Average point distance: {avg_dist:.3f}")

# MUCH smaller voxel size - keep more points!
pcd = pcd.voxel_down_sample(voxel_size=avg_dist * 2)  # Changed from 1.0
print(f"[INFO] Downsampled to {len(pcd.points)} points")

# Estimate normals
pcd.estimate_normals(search_param=o3d.geometry.KDTreeSearchParamHybrid(radius=avg_dist * 5, max_nn=30))
pcd.orient_normals_consistent_tangent_plane(100)

# Use radii based on actual point spacing
radii = [avg_dist * 1.5, avg_dist * 3, avg_dist * 5, avg_dist * 8]
print(f"[INFO] Using radii: {radii}")
print("[INFO] Running Ball Pivoting reconstruction...")
mesh = o3d.geometry.TriangleMesh.create_from_point_cloud_ball_pivoting(
    pcd,
    o3d.utility.DoubleVector(radii)
)
print(f"[INFO] Mesh has {len(mesh.vertices)} vertices and {len(mesh.triangles)} triangles")

# Cleanup
mesh.remove_duplicated_vertices()
mesh.remove_degenerate_triangles()
mesh.remove_duplicated_triangles()
mesh = mesh.filter_smooth_simple(number_of_iterations=1)

o3d.io.write_triangle_mesh(MESH_OUTPUT, mesh)
print(f"[DONE] Mesh saved to {MESH_OUTPUT}")