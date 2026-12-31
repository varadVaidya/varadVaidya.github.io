---
title: "Field-Portable RTK Base Box (rtkbin)"
date: 2026-12-28
category: "hardware"
status: "bench"
stack: ["CadQuery", "ESP-IDF 5.5.7", "u-blox F9P", "XIAO ESP32-S3"]
specs: "148 g (v2, down from 317 g) · 3S2P 21700 · RTCM3 UDP 13320"
media:
  poster: "hero.png"
description: "Parametric tripod-strapped RTK base station with a slide-out 3S pack, WiFi RTCM3 streaming, web UI, and OTA rollback."
draft: true
---

## Overview

A compact, field-portable RTK base enclosure generated parametrically in **CadQuery** and printed in PETG to strap directly onto a survey tripod's center rod (5/8"-11 antenna mount). It houses a **u-blox F9P**, **XIAO ESP32-S3**, BEC, and a quick-swap **3S2P 21700** battery pack that slides out of the side without unstrapping the enclosure from the rod.

![Exploded CAD view of the RTK base box](exploded.png)
*Two-part hood-and-tray PETG design using only two M3 heat-set inserts and hook-and-loop straps.*

## Firmware Architecture

Built on **ESP-IDF 5.5.7** for the XIAO ESP32-S3 (firmware built cleanly; hardware bench-test of the USB-C link to the F9P is pending):

- Streams **RTCM3 corrections** from the F9P over WiFi UDP (port `13320`) directly to QGroundControl.
- Embedded web configuration UI for survey mode (automatic / every start / known coordinates), survey duration/accuracy, and networking.
- Supports **OTA rollback** and a 5-second BOOT-button factory reset.

![Internal electronics tray layout](tray.png)
*Tray layout routing the XT60 drip loop, strain-relief notch, BEC, XIAO ESP32-S3, and F9P.*

{{< callout type="lessons" >}}
- **v2 weight cut**: Iterating wall thicknesses and tray geometry brought the printed enclosure down from **317 g to 148 g** while preserving tool-less battery swaps.
- **Power-line gotcha**: Because the XIAO's 5 V pin and USB power share the same rail, the battery must always be unplugged before flashing over USB.
- **Retention ledge**: Added a 6.5 mm high / 7 mm thick retention bar so the battery pack cannot slide out if the side strap loosens in the field.
{{< /callout >}}
