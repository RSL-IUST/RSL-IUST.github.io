---
title: "ربات متحرک لنا"
weight: 10
cover: "lmr-one-revised.jpg"
dois:
  - "10.1109/ICEE67339.2025.11213761"
facts:
  - { label: "سیستم حرکتی", value: "دیفرانسیلی، با چرخ هرزگرد عقب", source: "Lenna-Mobile-Robot-ONE" }
  - { label: "معماری کنترل", value: "دو لایه: برد سطح بالا و برد سطح پایین، متصل از طریق UART", source: "Lenna-Mobile-Robot-ONE" }
  - { label: "رایانه سطح بالا", value: "NVIDIA Jetson Nano B01 (ROS 1), Jetson Orin Nano (ROS 2)", source: "Lenna-Mobile-Robot-ONE", ltr: true }
  - { label: "برد سطح پایین", value: "Bardia board, STM32F407VGT6", source: "LMR-MCU-Board", ltr: true }
  - { label: "درایور موتور", value: "L298 dual H-bridge", source: "LMR-MCU-Board", ltr: true }
  - { label: "موتورها", value: "دو موتور DC مدل ZGA25 با انکودر، کنترل سرعت چرخ با PID", source: "LMR-MCU-Board" }
  - { label: "مدل‌سازی موتور", value: "شناسایی سیستم با MATLAB / Simulink Desktop Real-Time", source: "LMR-MCU-Board" }
  - { label: "IMU", value: "GY-87 (MPU-6050 + HMC5883L), complementary filter", source: "LMR-MCU-Board", ltr: true }
  - { label: "باتری", value: "3S Li-ion, BMS, 12.6 V, 2200 mAh", source: "LMR-MCU-Board", ltr: true }
  - { label: "لایدار", value: "LDROBOT LD19", source: "Lenna-Mobile-Robot2", ltr: true }
  - { label: "ارتباط با رایانه", value: "UART, 115200 baud, checksum", source: "Lenna-Mobile-Robot2", ltr: true }
  - { label: "شعاع چرخ", value: "0.0325 m", source: "Lenna-Mobile-Robot2", ltr: true }
  - { label: "دوربین استریو", value: "2 × IMX219-83, ICM-20948 IMU", source: "Lenna-Stereo-Camera", ltr: true }
  - { label: "نرم‌افزار", value: "ROS 1 Noetic; ROS 2 Humble, Jazzy", source: "Lenna-Mobile-Robot2", ltr: true }
  - { label: "SLAM و ناوبری", value: "GMapping, Hector SLAM, slam_toolbox, AMCL, move_base", source: "Lenna-Mobile-Robot-ONE", ltr: true }
  - { label: "شبیه‌سازی", value: "Gazebo, RViz, web URDF viewer", source: "LMR-Simulation", ltr: true }
  - { label: "طراحی مکانیکی", value: "SolidWorks؛ فایل‌های CAD و مش", source: "LMR-CAD" }
repos:
  - { name: "Lenna-Mobile-Robot-ONE", text: "مستندات سکو و نرم‌افزار ROS 1" }
  - { name: "Lenna-Mobile-Robot2", text: "رابط سخت‌افزاری ROS 2، فایل‌های راه‌اندازی، درایور لایدار" }
  - { name: "LMR-MCU-Board", text: "برد باردیا: شماتیک، PCB، فریم‌ور STM32، شناسایی موتور" }
  - { name: "Lenna-Stereo-Camera", text: "تصویربرداری استریو، کالیبراسیون، تخمین عمق، نودهای ROS 2" }
  - { name: "LMR-Simulation", text: "مدل URDF، شبیه‌سازی Gazebo، نمونه‌های SLAM و ناوبری" }
  - { name: "LMR-CAD", text: "مدل‌های SolidWorks و مش‌های خروجی" }
  - { name: "LMRO-Communication-Shield", text: "شیلد ارتباطی ایزوله بین Jetson و کنترلر نهفته" }
---

ربات متحرک لنا یک ربات چرخ‌دار با سیستم حرکتی دیفرانسیلی برای پژوهش و آموزش است. کنترل این ربات در دو لایه انجام می‌شود. برد سطح بالا، یک NVIDIA Jetson، نرم‌افزار ROS را اجرا و داده‌های لایدار را پردازش می‌کند. برد سطح پایین، برد باردیا که در آزمایشگاه طراحی شده است، حسگرها را می‌خواند و حلقه‌های کنترل سرعت چرخ‌ها را می‌بندد. ارتباط دو برد از طریق UART و با یک پروتکل بسته‌ای اختصاصی برقرار است.

ربات متحرک لنا ONE با ROS 1 کار می‌کند. ربات متحرک لنا ۲ همان معماری سطح پایین و برد باردیا را حفظ کرده، با ROS 2 کار می‌کند و یک ماژول دوربین استریو شامل دو حسگر IMX219-83 و یک IMU مدل ICM-20948 دارد.

{{< figure src="lmr-one-revised.jpg" caption="ربات متحرک لنا ONE، نسخه بازطراحی‌شده." source="https://github.com/RSRL-IUST/Lenna-Mobile-Robot-ONE" >}}

{{< model3d src="lenna.glb" poster="lenna-3d.png" caption="مدل سه‌بعدی ربات متحرک لنا ONE." source="https://github.com/RSRL-IUST/LMR-Simulation" >}}

{{< model3d src="lenna2.glb" poster="lenna2-3d.png" caption="مدل سه‌بعدی ربات متحرک لنا ۲." >}}

{{< figure src="exploded.svg" caption="نمای انفجاری نسخه بازطراحی‌شده و اجزای آن." source="https://github.com/RSRL-IUST/Lenna-Mobile-Robot-ONE" >}}

{{< figure src="physical-architecture.svg" caption="معماری فیزیکی: برد سطح بالا، برد سطح پایین، حسگرها و عملگرها." source="https://github.com/RSRL-IUST/Lenna-Mobile-Robot-ONE" >}}

{{< figure src="hierarchical-architecture.png" caption="معماری کنترل سلسله‌مراتبی. برد سطح پایین دینامیک موتورها را تنظیم می‌کند و برد سطح بالا در سطح سرعت کار می‌کند." source="https://github.com/RSRL-IUST/Lenna-Mobile-Robot-ONE" >}}

{{< figure src="bardia-board.jpg" caption="برد کنترلر سطح پایین باردیا (STM32F407VGT6)." source="https://github.com/RSRL-IUST/LMR-MCU-Board" >}}

{{< figure src="lmr2.jpg" caption="ربات متحرک لنا ۲ با ماژول دوربین استریو." >}}

{{< figure src="urdf-rviz.jpg" caption="مدل ربات (URDF) در RViz." source="https://github.com/RSRL-IUST/LMR-Simulation" >}}
