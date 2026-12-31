---
title: "Kuka youBot Mobile Manipulation (Coursera Capstone)"
date: 2020-11-18
tier: "archive"
status: "archived"
venue: "Coursera Modern Robotics Capstone"
role: "Author"
description: "Final capstone project for the Coursera Modern Robotics specialization: SE(3) trajectory planning and feedforward+PI control of a Kuka youBot."
hero:
  image: "hero.png"
  alt: "Kuka youBot mobile manipulator simulation"
links:
  code: "https://github.com/varadVaidya/Capstone2.0"
  video: "https://www.youtube.com/watch?v=4ChucdYt1sA"
tags: ["control", "manipulation", "modern-robotics", "coursera"]
---

## Overview

This project is the **final Capstone Project of the Coursera *Modern Robotics* specialization** (Northwestern University). It demonstrates trajectory planning, kinematic simulation, and closed-loop control of the **Kuka youBot**—a mobile manipulator combining a 4-mecanum-wheel omnidirectional base with a 5-DOF arm.

- **Mobile Manipulator Simulation**: Simulates the coupled 5-DOF arm and omnidirectional base in Python using the [`ModernRobotics`](https://github.com/NxRLab/ModernRobotics) library, with CoppeliaSim for visualization.
- **Trajectory Planning**: Generates pick-and-place end-effector trajectories in `SE(3)` to move a cube between target poses.
- **Feedforward + PI Control**: Tracks the reference trajectory using a spatial twist command mapped to wheel and joint velocities via the mobile manipulator Jacobian.

![Error plot from simulation](error_plot.png)
*Tracking error plot from a representative simulation run: orientation error remains near zero while position error converges smoothly.*

## Reference

Mathematical formulations and problem specifications follow the [Northwestern Modern Robotics Mobile Manipulation Capstone](https://hades.mech.northwestern.edu/index.php/Mobile_Manipulation_Capstone).
