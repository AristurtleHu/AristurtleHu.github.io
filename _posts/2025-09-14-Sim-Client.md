---
title: 'LAN-based Simulator'
date: 2025-09-14
permalink: /posts/LAN-based-Simulator/
categories: [Internships]
tags:
  - Internship
  - GNSS
  - LAN-based
  - Simulator
  - Python
---

A PySide6 desktop client for configuring and monitoring a LAN-based GNSS satellite simulator.

Built during the internship at Shanghai Azimuth Data Technology.

<div align="center">
    <figure>
        <img src="/images/intern/azimuth/layout.png" alt="Simulator client layout">
            <figcaption><em>Fig: Simulator client layout with the control panel on the left and live monitoring on the right</em></figcaption>
    </figure>
</div>

&nbsp;

<div align="center">
    <figure>
        <img src="/images/intern/azimuth/ephemeris.png" alt="Ephemeris table">
            <figcaption><em>Fig: Live ephemeris table</em></figcaption>
    </figure>
</div>

&nbsp;

## Overview

The simulator client connects to a GNSS constellation simulator over the local network and lets the user define satellite trajectories, send simulation tasks, and inspect the resulting messages. The interface is split into a control panel for task setup and a monitoring panel for live status, NMEA output, sky plot, and ephemeris data.

## Trajectory Modes

1. **Typical trajectories** — static, straight line, circular, and spiral paths with configurable physical parameters.
2. **File trajectories** — external `.nmea` (GGA) or LEO `.alm` trajectory files parsed by dedicated parsers.
3. **Parameter import** — define satellite trajectories directly from orbital elements.

## Monitoring and Configuration

- **Live status logs and NMEA output:** inspect simulator status messages and received NMEA sentences (GGA, GSA, GSV).
- **Sky plot:** visualize satellite azimuth and elevation in real time.
- **Ephemeris table:** structured display of the detailed navigation data received from the simulator.
- **Configuration persistence:** settings are saved on exit and restored on the next launch.

## Architecture

```text
app/     application controller, main window, settings manager, task service, UI widgets
core/    constants, data models, network client
parsers/ ALM almanac, LEO almanac, and NMEA file parsers
utils/   checksum helper, NMEA generator, time converter
```

The task service builds and sends simulation requests, while `network_client.py` handles communication with the simulator and the parser utilities convert almanac files, NMEA GGA, and orbital parameters into simulator task payloads.
