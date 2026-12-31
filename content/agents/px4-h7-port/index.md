---
title: "PX4 Hardware Porting for H7 Flight Controllers"
date: 2026-12-18
category: "firmware"
status: "bench"
stack: ["PX4 v1.18", "STM32H743", "NuttX", "Board Bring-Up"]
specs: "GEPRC TAKER H743 Mini · Holybro Kakute H7 Mini"
media:
  poster: "hero.png"
description: "Agent-assisted PX4 v1.18 board target creation and pin-map verification for the GEPRC TAKER H743 Mini flight controller."
draft: true
---

## Overview

A hardware bring-up workbench for porting **PX4 v1.18** to the **GEPRC TAKER H743 Mini (rev V1.1)** (`STM32H743VIH6`, TFBGA100, 2 MB flash, 480 MHz), cross-referencing ArduPilot's `hwdef.dat`, existing PX4 H7 board precedents (`kakuteh7mini`, `micoair/h743`, `corvon/743v2`), and physical board photographs to verify chip markings and pad labels.

Both the **bootloader** and **default PX4 firmware target** (`geprc_taker-h743-mini_bootloader`, `geprc_taker-h743-mini_default`) compile cleanly. Physical flashing and Betaflight CLI `resource`/`timer`/`dma` cross-checks are the next step.

![GEPRC TAKER H743 Mini bottom PCB view](bottom.png)
*Board pinout and component verification reference used during PX4 port review.*

{{< callout type="lessons" >}}
- **IMU silicon variants**: Board revisions can ship with either an `ICM-42688-P` or an `LSM6DSK320X` (for which PX4 lacks a driver)—always verify physical chip markings before flashing.
- **No VBUS sense pin**: Modeled after PX4's `3dr/ctrl-n1` precedent for handling USB detection safely when hardware omits a dedicated VBUS sense line.
- **Dual-crystal check**: The 8 MHz crystal serves the STM32H743 HSE clock, whereas the 27 MHz crystal belongs solely to the onboard AT7456E OSD chip.
{{< /callout >}}
