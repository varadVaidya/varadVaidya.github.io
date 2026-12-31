---
title: "Obstacle Avoidance using Dynamic Movement Primitives"
date: 2021-10-13
tier: "featured"
status: "completed"
venue: "IIT Delhi Internship"
role: "Research Intern"
metrics: "6-DOF Kuka LBR iiwa · Cartesian & Quaternion DMPs · 22 GitHub stars"
description: "Cartesian, joint-space, and singularity-free quaternion DMPs with static and dynamic potential-field obstacle avoidance."
hero:
  image: "hero.png"
  alt: "6-DOF Kuka LBR iiwa obstacle avoidance with Dynamic Movement Primitives in PyBullet"
links:
  code: "https://github.com/varadVaidya/dmp"
  report: "https://github.com/varadVaidya/dmp-report"
tags: ["imitation-learning", "dmp", "manipulation", "pybullet"]
---

## Overview

During my research internship at the **Indian Institute of Technology Delhi** *(Apr – Oct 2021)*, guided by **Prof. S. K. Saha** and **Deepak Raina**, I developed motion-generation and obstacle-avoidance algorithms based on **Dynamic Movement Primitives (DMPs)** for robotic manipulators simulated in PyBullet.

## Technical Summary

- **Joint-space & Cartesian DMPs**: Implemented classical trajectory encoding with spatial and temporal scaling across 1D, 2D, 3D, and 6-DOF Kuka LBR iiwa tasks.
- **Quaternion Orientation DMPs**: Implemented singularity-free unit-quaternion orientation DMPs so full pose trajectories adapt smoothly without Euler-angle gimbal lock.
- **Obstacle Avoidance**: Integrated static and dynamic potential-field coupling terms to handle single and multiple point-like obstacles online while preserving goal convergence.
- **Documentation & Reproducibility**: Released both the simulation codebase (`varadVaidya/dmp`, including single- and multi-obstacle demo clips) and the complete 4-chapter LaTeX technical report (`varadVaidya/dmp-report`).

![Obstacle avoidance trajectory in 2D](obstacle_avoidance.png)
*Multi-obstacle trajectory deflection produced by potential-field coupling terms.*
