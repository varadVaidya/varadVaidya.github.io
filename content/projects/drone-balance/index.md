---
title: "Two-Arm Quadcopter Balance System"
date: 2020-03-01
tier: "archive"
status: "archived"
venue: "Undergraduate · IvLabs"
role: "Team Member"
description: "Wood-and-metal benchtop two-arm balance rig using PID control and an MPU-9250 complementary filter on Arduino Uno."
hero:
  image: "hero.png"
  alt: "Two-arm PID balance rig"
links:
  code: "https://github.com/rajesh3699/2ArmPid"
  video: "https://www.youtube.com/watch?v=0rf5-bUTrOY"
tags: ["drone", "control", "PID"]
---

## Overview

Design, fabrication, and testing of a benchtop two-arm quadcopter balance rig controlled by an Arduino Uno. Two BLDC motors mounted on opposite arms are driven via PWM signals computed by a PID controller, using pitch estimates fused from an MPU-9250 IMU via a complementary filter.

## Challenges

The prototype used construction wood and threaded metal rods for low cost and rapid iteration. Mechanical imperfections caused motor vibrations to noticeably perturb the attitude measurements. Further hardware work was halted due to the COVID-19 pandemic.
