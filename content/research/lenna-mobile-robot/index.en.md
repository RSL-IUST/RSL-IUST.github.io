---
title: "Lenna Mobile Robot"
weight: 10
cover: "lmr-one-revised.jpg"
dois:
  - "10.1109/ICEE67339.2025.11213761"
facts:
  - { label: "Drive", value: "Differential drive, rear caster", source: "Lenna-Mobile-Robot-ONE" }
  - { label: "Control architecture", value: "Two layers: high-level board and low-level board, linked over UART", source: "Lenna-Mobile-Robot-ONE" }
  - { label: "High-level computer", value: "NVIDIA Jetson Nano B01 (ROS 1), Jetson Orin Nano (ROS 2)", source: "Lenna-Mobile-Robot-ONE" }
  - { label: "Low-level board", value: "Bardia board, STM32F407VGT6", source: "LMR-MCU-Board", ltr: true }
  - { label: "Motor driver", value: "L298 dual H-bridge", source: "LMR-MCU-Board", ltr: true }
  - { label: "Motors", value: "2 × ZGA25 DC, quadrature encoders, PID wheel-speed control", source: "LMR-MCU-Board" }
  - { label: "Motor modelling", value: "System identification in MATLAB / Simulink Desktop Real-Time", source: "LMR-MCU-Board" }
  - { label: "IMU", value: "GY-87 (MPU-6050 + HMC5883L), complementary filter", source: "LMR-MCU-Board" }
  - { label: "Battery", value: "3S Li-ion with BMS, 12.6 V, 2200 mAh", source: "LMR-MCU-Board" }
  - { label: "LiDAR", value: "LDROBOT LD19", source: "Lenna-Mobile-Robot2", ltr: true }
  - { label: "Host link", value: "UART, 115200 baud, checksummed packets", source: "Lenna-Mobile-Robot2" }
  - { label: "Wheel radius", value: "0.0325 m", source: "Lenna-Mobile-Robot2", ltr: true }
  - { label: "Stereo camera", value: "2 × IMX219-83, ICM-20948 IMU", source: "Lenna-Stereo-Camera", ltr: true }
  - { label: "Software", value: "ROS 1 Noetic; ROS 2 Humble, Jazzy", source: "Lenna-Mobile-Robot2" }
  - { label: "SLAM and navigation", value: "GMapping, Hector SLAM, slam_toolbox, AMCL, move_base", source: "Lenna-Mobile-Robot-ONE", ltr: true }
  - { label: "Simulation", value: "Gazebo, RViz, web URDF viewer", source: "LMR-Simulation" }
  - { label: "Mechanical design", value: "SolidWorks; CAD files and meshes", source: "LMR-CAD" }
repos:
  - { name: "Lenna-Mobile-Robot-ONE", text: "Platform documentation and ROS 1 software" }
  - { name: "Lenna-Mobile-Robot2", text: "ROS 2 hardware interface, launch files, LiDAR driver" }
  - { name: "LMR-MCU-Board", text: "Bardia board: schematics, PCB, STM32 firmware, motor identification" }
  - { name: "Lenna-Stereo-Camera", text: "Stereo capture, calibration, depth estimation, ROS 2 nodes" }
  - { name: "LMR-Simulation", text: "URDF, Gazebo simulation, SLAM and navigation demos" }
  - { name: "LMR-CAD", text: "SolidWorks models and exported meshes" }
  - { name: "LMRO-Communication-Shield", text: "Isolated communication shield between the Jetson and the embedded controller" }
---

Lenna Mobile Robot is a differential-drive wheeled robot for research and education. Its control is split into two layers. A high-level board, an NVIDIA Jetson, runs ROS and processes the LiDAR. A low-level board designed in the lab, the Bardia board, reads the sensors and closes the wheel-speed loops. The two boards communicate over UART with a custom packet protocol.

Lenna Mobile Robot ONE runs ROS 1. Lenna Mobile Robot 2 keeps the same low-level architecture and Bardia board, runs ROS 2, and carries a stereo camera module built from two IMX219-83 sensors and an ICM-20948 IMU.

{{< figure src="lmr-one-revised.jpg" caption="Lenna Mobile Robot ONE, revised model." source="https://github.com/RSRL-IUST/Lenna-Mobile-Robot-ONE" >}}

{{< model3d src="lenna.glb" poster="lenna-3d.png" caption="3D model of Lenna Mobile Robot ONE." source="https://github.com/RSRL-IUST/LMR-Simulation" >}}

{{< model3d src="lenna2.glb" poster="lenna2-3d.png" caption="3D model of Lenna Mobile Robot 2." >}}

{{< figure src="exploded.svg" caption="Exploded view of the revised model and its components." source="https://github.com/RSRL-IUST/Lenna-Mobile-Robot-ONE" >}}

{{< figure src="physical-architecture.svg" caption="Physical architecture: high-level board, low-level board, sensors and actuators." source="https://github.com/RSRL-IUST/Lenna-Mobile-Robot-ONE" >}}

{{< figure src="hierarchical-architecture.png" caption="Hierarchical control architecture. The low-level board regulates motor dynamics; the high-level board works at the velocity level." source="https://github.com/RSRL-IUST/Lenna-Mobile-Robot-ONE" >}}

{{< figure src="bardia-board.jpg" caption="Bardia low-level controller board (STM32F407VGT6)." source="https://github.com/RSRL-IUST/LMR-MCU-Board" >}}

{{< figure src="lmr2.jpg" caption="Lenna Mobile Robot 2 with the stereo camera module." >}}

{{< figure src="urdf-rviz.jpg" caption="Robot model (URDF) in RViz." source="https://github.com/RSRL-IUST/LMR-Simulation" >}}
