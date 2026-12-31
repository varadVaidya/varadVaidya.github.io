---
title: "Parametric Code-as-CAD + FEA Multirotor Fleet"
date: 2026-12-27
category: "cad"
status: "bench"
stack: ["CadQuery", "Python FEA", "Blender", "PAHT-CF / Carbon"]
specs: "2.5\" to 13\" frames · modal & vibration sweeps"
media:
  poster: "hero.png"
description: "A family of research quadrotor airframes (2.5\" to 13\") authored as parametric code with structural FEA and flex-vs-rate-gain analysis."
draft: true
---

## Overview

Rather than manually clicking through GUI sketches every time payload mass, standoff spacing, or sensor stacks change, these airframes are written as **parametric Python / CadQuery scripts** paired with automated `.step`/`.3mf` exports and structural/modal simulations—co-developed with coding agents to rapidly iterate stiff, printable research frames.

## Airframe Lineup

### 5" Hybrid Carbon / PAHT-CF Research Quad
220 mm frame evaluated in simulation across a **1.42 kg heavy build** (Jetson A603 + Livox Mid-360 + D435) and a **0.93 kg light build** (Pi 5). Simulation compared base/top plate layups across 8 static load cases, modal frequencies, G6.3 motor-imbalance vibration at the FC/LiDAR, and pitch rate-gain flex stability limits (with and without notch filtering).

![5-inch hybrid research quad isometric render](hero.png)
*5" research airframe carrying compute, depth camera, and 3D LiDAR.*

### 7" X-Quad & 13" Splayed Warren-Truss Heavy Quad
Parametric 300 mm 7" frame with hollow box arms and isogrid plates, plus a 550 mm **13" heavy research quad** featuring splayed PAHT-CF Warren-truss web arms reinforced with carbon tubes and analyzed via 3D FE and Campbell vibration sweeps.

![13-inch Warren-truss arm render](arm13_truss.png)
*Splayed PAHT-CF Warren-truss arm geometry for the 13" heavy multirotor.*

![7-inch PAHT-CF X-quad render](frame7.png)
*7" X-quad with hollow box arms and isogrid center plates.*

### 2.5" Single-Plate & Nano 2.5" Frames
Lightweight PAHT-CF single-plate 2.5" design (triangle 3S 21700 pack, inverted motors, 1.8 mm / 2.7 mm variants) alongside a Blender-smoothed Nano 2.5" remix sized for 1202.5 motors.

![2.5-inch single-plate PAHT-CF render](frame25.png)
*Single-plate 2.5" airframe with inverted motors and triangle 21700 battery layout.*

![Nano 2.5-inch quad render](nano25.png)
*Nano 2.5" frame remix sized for 1202.5 motors.*

{{< callout type="lessons" >}}
- **Avoid 1 mm carbon top plates** on heavy 5" builds: simulated first bending mode drops to ~31 Hz, reducing un-notched pitch gain margin. A 3 mm carbon base (fibers aligned along frame axes) with a 1.5 mm carbon or 3 mm PAHT-CF top stays above 51 Hz.
- **Moisture / temperature derating matters**: Modeling 30–50% stiffness drop on PAHT-CF shifts the first mode from 49 Hz down to 42 / 35 Hz—valuable to check before printing load-bearing plates.
- **Simulation disclaimer**: All stiffness, modal, and vibration numbers come from linear FEA models and still require physical tap/flight verification.
{{< /callout >}}
