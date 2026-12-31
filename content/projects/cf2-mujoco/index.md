---
title: "Bitcraze Crazyflie 2 in MuJoCo Menagerie"
date: 2024-03-11
tier: "systems"
status: "merged"
venue: "Open Source · PR #46"
role: "Contributor"
metrics: "Merged into google-deepmind/mujoco_menagerie"
description: "Authored and upstreamed the official Bitcraze Crazyflie 2 MuJoCo XML model and 32 convex collision meshes."
hero:
  image: "hero.png"
  alt: "Bitcraze Crazyflie 2 model rendered in MuJoCo"
links:
  pr: "https://github.com/google-deepmind/mujoco_menagerie/pull/46"
  code: "https://github.com/varadVaidya/cf2_mujoco"
tags: ["mujoco", "crazyflie", "simulation", "open-source"]
---

## Overview

As part of building accurate micro-quadrotor simulations in MuJoCo, I created a clean Blender-to-MJCF conversion of the **Bitcraze Crazyflie 2** with accurate inertial properties, actuator definitions, and **32 decomposed collision meshes**.

The model was reviewed and merged upstream into Google DeepMind's [`mujoco_menagerie`](https://github.com/google-deepmind/mujoco_menagerie/pull/46) (`bitcraze_crazyflie_2/`), making it directly available to researchers and robotics engineers worldwide.
