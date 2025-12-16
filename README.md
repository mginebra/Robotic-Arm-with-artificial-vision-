# Robotic-Arm-with-artificial-vision-

This project was developed in 2019 for the Robotics and Signal Processing course.
This repository contains a set of programs developed to control a robotic arm using Arduino.
The project explores different interaction methods, including:

* Manual movement control 
* Servo motor calibration 
* Light sensor–based autonomous movement 
* Keyboard-based remote control 
* Recording and automatic playback of movement sequences

Each file represents a different module or experiment used during development.
The project was originally created as part of an educational robotics initiative.

**Repository Structure**
1. robotic_arm_with_light_sensor.cpp: This Arduino program implements autonomous movement using four analog light sensors.
The robotic arm adjusts its position depending on the detected light intensity.

2. robotic_arm_arduino.cpp:This Arduino file provides manual control of the robotic arm using serial input.
Each ASCII character received over the serial port represents a movement command. The sketch updates servo positions incrementally and prints the current angles for monitoring.
It is intended to be used together with the Python controller in this repository.

3. robotic_arm_controller.py: This Python script provides an interactive keyboard-based controller for the robotic arm via serial communication.
It supports three features: Real-time manual control, Movement recording and Automatic playback.
4. Checkers: This project provides several scripts that enable autonomous control of a robotic arm playing checkers, using computer vision to interpret the board and guide its movements.