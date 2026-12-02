# Vision-Assisted 4-DoF Robotic Arm

An automated pick-and-place object sorting system that combines real-time computer vision with embedded robotics. Using a live USB webcam feed, the system detects and classifies objects in Python/OpenCV and transmits serial control commands to an Arduino Uno and PCA9685 PWM driver to actuate a 4-DoF acrylic robotic arm.

## Hardware Components
* **Microcontroller:** Arduino Uno
* **Servo Driver:** PCA9685 16-Channel 12-bit PWM Servo Driver
* **Actuators:** 4x SG90 Micro Servo Motors
* **Chassis:** 4-DoF Acrylic Robotic Arm Frame
* **Vision Sensor:** Standard USB Webcam
* **Power Supply:** External 5V DC power supply (for the PCA9685 servo rail)

## Software & Tools
* **Computer Vision & Host Logic:** Python, OpenCV (`cv2`), PySerial
* **Development Environment:** Jupyter Notebook / Python
* **Embedded Firmware:** Arduino IDE (C/C++)

## System Architecture
1. **Image Capture & Processing:** A USB webcam captures real-time video frames processed in a Python/OpenCV pipeline.
2. **Object Detection:** Target objects are identified and localized (by color/contour/position) to determine the required sorting zone.
3. **Serial Communication:** Target coordinates or sorting commands are transmitted from Python to the Arduino Uno over USB Serial (`pyserial`).
4. **Servo Actuation:** The Arduino Uno translates received commands into smooth PWM signals via the PCA9685 driver over I2C to control the 4-DoF SG90 servos for pick-and-place execution.

## Repository Structure
* `arduino.ino` — Arduino sketch for receiving serial commands and driving the SG90 servos via the PCA9685 PWM driver.
* `visionassorting.py` — Main Python/OpenCV object detection, classification, and serial communication script.
* `webcam.py` — USB webcam capture and frame testing utility.

## Setup & Usage
1. **Hardware Wiring:** Connect the PCA9685 driver to the Arduino Uno via I2C (`SDA` to `A4`, `SCL` to `A5`), attach the 4 SG90 servos to channels `0–3`, and connect an external 5V supply to the PCA9685 `V+` terminal.
2. **Upload Firmware:** Open `arduino.ino` in the Arduino IDE, select your board and COM port, and upload the code.
3. **Install Dependencies:**
   ```bash
   pip install opencv-python pyserial numpy
