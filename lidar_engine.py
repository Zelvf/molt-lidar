import open3d as o3d
import numpy as np
import sys
import os

class MoltLidarEngine:
    def __init__(self, file_path):
        self.file_path = file_path
        self.pcd = None

    def load_data(self):
        """Loads a point cloud from standard 3D formats (PLY, PCD, XYZ)."""
        print(f"📂 Loading 3D Data: {os.path.basename(self.file_path)}")
        self.pcd = o3d.io.read_point_cloud(self.file_path)
        if self.pcd.is_empty():
            print("❌ Error: Failed to load point cloud or file is empty.")
            return False
        print(f"✅ Loaded {len(self.pcd.points)} points.")
        return True

    def process_cloud(self):
        """Performs high-complexity spatial processing."""
        print("🛠️ Processing: Removing statistical outliers...")
        # Statistical Outlier Removal (Denoising)
        cl, ind = self.pcd.remove_statistical_outlier(nb_neighbors=20, std_ratio=2.0)
        self.pcd = self.pcd.select_by_index(ind)
        print(f"✨ Denoised: {len(self.pcd.points)} points remaining.")

        print("🛠️ Processing: Segmenting Ground Plane (RANSAC)...")
        # Plane Segmentation (Finding the floor/table)
        plane_model, inliers = self.pcd.segment_plane(distance_threshold=0.01,
                                                      ransac_n=3,
                                                      num_iterations=1000)
        [a, b, c, d] = plane_model
        print(f"📐 Plane Equation: {a:.2f}x + {b:.2f}y + {c:.2f}z + {d:.2f} = 0")
        
        # Color code the plane for visualization
        inlier_cloud = self.pcd.select_by_index(inliers)
        inlier_cloud.paint_uniform_color([1.0, 0, 0]) # Red for the plane
        outlier_cloud = self.pcd.select_by_index(inliers, invert=True)
        outlier_cloud.paint_uniform_color([0.5, 0.5, 0.5]) # Gray for the rest
        
        self.pcd = inlier_cloud + outlier_cloud

    def visualize(self):
        """Launches a high-performance 3D rendering window."""
        print("🎮 Launching 3D Interactive Viewer...")
        o3d.visualization.draw_geometries([self.pcd],
                                          window_name="zelvf Molt-Lidar Visualizer",
                                          width=1280, height=720,
                                          left=50, top=50,
                                          mesh_show_back_face=True)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python lidar_engine.py <path_to_3d_file.ply>")
        print("Note: Supports .ply, .pcd, .xyz, .pts, .asc")
    else:
        path = sys.argv[1]
        if not os.path.exists(path):
            print(f"❌ File not found: {path}")
            sys.exit(1)

        engine = MoltLidarEngine(path)
        if engine.load_data():
            engine.process_cloud()
            engine.visualize()
