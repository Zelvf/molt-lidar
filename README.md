# 🧊 Molt-Lidar: 3D Spatial Intelligence Engine

A high-performance Python CLI tool designed for the ingestion, processing, and visualization of 3D Point Cloud data. Built to handle complex spatial datasets from Lidar, Photogrammetry, and Depth sensors.

---

### 🔬 Technical Implementation
Molt-Lidar implements a sophisticated 3D Computer Vision pipeline using the `Open3D` engine and `NumPy` for low-level spatial matrices.

*   **Statistical Outlier Removal (SOR):** Implements a Gaussian-based denoising algorithm to prune noise from raw sensor streams by calculating the mean distance to neighbors.
*   **RANSAC Plane Segmentation:** Uses the **Random Sample Consensus (RANSAC)** algorithm to perform high-precision geometric segmentation of dominant planes (e.g., floors, walls, or PCBs).
*   **Volumetric Visualization:** Executes a dedicated interactive 3D rendering thread with support for real-time camera manipulation and spatial color-coding.
*   **Cross-Format Ingestion:** Engineered to support a wide range of industry-standard 3D formats including `.ply`, `.pcd`, `.xyz`, and `.pts`.

### 🛠️ Core Engineering Stack
*   **3D Engine:** Open3D
*   **Numerical Computing:** NumPy
*   **Language:** Python 3.x
*   **Domain:** Computer Vision, Robotics, Lidar Engineering, Data Science

---

### 🚀 Getting Started

#### Install Dependencies
```bash
pip install open3d numpy
```

#### Running the Engine
Point the engine to any 3D data file:
```bash
python lidar_engine.py data/scan_01.ply
```

---

### 📐 Features
*   **Interactive Controls:** Rotate, zoom, and pan through 3D space.
*   **Automatic Denoising:** Cleans up raw sensor "salt-and-pepper" noise.
*   **Geometric Detection:** Automatically identifies and highlights the ground plane in red.

---
<p align="center">
  <sub>Part of the <b>zelvf</b> Internal Tooling Library. 🧊 🔌 🎮</sub>
</p>
