# 3DScanner

A complete 3D scanning system using servo-controlled LIDAR sensors to capture and reconstruct 3D point clouds and mesh models.

## Overview

This project implements a hardware and software solution for automated 3D scanning. It uses:
- **Hardware**: Arduino-controlled servo motors to rotate LIDAR sensors in 3D space
- **Software**: Python-based pipeline for data processing, mesh generation, and visualization

## Project Structure

```
3DScanner/
├── ardu_code/                          # Arduino firmware
│   ├── servo_controll/                 # Servo motor control
│   │   └── servo_controller/
│   │       └── servo_controller.ino
│   └── single_motor_controll/          # Single motor control (testing)
│       ├── single_motor_controll.ino
│       └── testing/
│           └── testing.ino
├── python_code/                        # Python processing pipeline
│   ├── main.py                         # Main entry point
│   ├── mesher.py                       # Mesh generation from point clouds
│   ├── transformer.py                  # Data transformation utilities
│   ├── visualizer.py                   # Visualization tools
│   ├── __libs/                         # Custom libraries
│   │   ├── LidarController.py          # LIDAR hardware interface
│   │   └── MotorController.py          # Motor control interface
│   ├── input/                          # Raw scan data
│   │   ├── raw_scan_1.csv
│   │   └── raw_scan_2.csv
│   ├── output/                         # Processed point clouds
│   │   ├── raw_scan_1.xyz
│   │   └── raw_scan_2.xyz
│   ├── mesh_out/                       # Generated meshes
│   ├── example.json                    # Example configuration
│   ├── example2.json
│   └── example3.json
└── schematics/                         # Hardware schematics and diagrams
```

## Components

### Hardware
- **LIDAR Sensor**: For 3D spatial data acquisition
- **Servo Motor**: For rotating LIDAR in 3D space
- **Arduino Board**: For driving servo and interfacing with LIDAR

### Software Stack
- **Python 3.x**: Main processing pipeline
- **Arduino IDE**: Firmware development and upload
- **Dependencies**: See `requirements.txt`

## Arduino Code

### `servo_controller.ino`
Controls servo motors for LIDAR positioning in 3D space. Handles:
- Servo angle adjustment
- Multi-axis rotation coordination
- Communication with host system

### `single_motor_controll.ino`
Single motor control implementation with testing capabilities.

## Python Pipeline

### `main.py`
Main entry point that coordinates the entire scanning and processing workflow.

### `mesher.py`
Converts point cloud data into 3D mesh models. Uses acquired scan data to generate surface meshes suitable for visualization and analysis.

### `transformer.py`
Data transformation utilities for:
- Coordinate system conversions
- Data format conversions (CSV → XYZ, etc.)
- Point cloud preprocessing

### `visualizer.py`
Visualization tools for:
- Point cloud display
- Mesh visualization
- Interactive 3D model exploration

### Custom Libraries (`__libs/`)

**LidarController.py**
- Interfaces with LIDAR hardware
- Handles sensor communication and data acquisition
- Processes raw sensor readings

**MotorController.py**
- Controls servo/motor hardware via Arduino
- Manages motor positioning and angles
- Handles movement coordination

## Data Flow

1. **Acquisition**: Arduino controls servo rotation while LIDAR captures 3D points
2. **Input**: Raw scan data collected in CSV format in `input/` folder
3. **Processing**: Python scripts transform and process point cloud data
4. **Output**: Generated point clouds in XYZ format in `output/` folder
5. **Meshing**: Creates 3D mesh models stored in `mesh_out/` folder
6. **Visualization**: Display and analyze results

## Usage

### Arduino Setup
1. Connect Arduino board to computer
2. Open `servo_controller/servo_controller.ino` in Arduino IDE
3. Select appropriate board and COM port
4. Upload firmware to Arduino

### Python Processing
1. Place raw scan CSV files in `python_code/input/`
2. Update configuration in example JSON files as needed
3. Run the processing pipeline:
   ```bash
   cd python_code
   python main.py
   ```
4. View results in `output/` and `mesh_out/` folders
5. Visualize with:
   ```bash
   python visualizer.py
   ```

## Configuration

Use the JSON example files to configure:
- Scan parameters
- Processing options
- Mesh generation settings
- Output formats

## Output Files

- **`.xyz` files**: 3D point cloud data (X, Y, Z coordinates)
- **Mesh files**: 3D model representations in standard mesh formats
- **Visualizations**: Interactive 3D displays and static images

## Notes

- Test configurations are available in the `testing/` directory
- Raw scan data should be in CSV format for processing
- Generated meshes can be imported into CAD or 3D modeling software

## Future Improvements

- Real-time scanning capability
- Multi-sensor array support
- Advanced mesh optimization
- Cloud-based processing integration
