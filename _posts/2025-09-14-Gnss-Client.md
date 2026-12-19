---
title: 'GNSS Client'
date: 2025-09-14
permalink: /posts/GNSS-Client/
categories: [Internships]
tags:
  - Internship
  - GNSS
  - Multi-COM
  - RTCM 3.3
  - NMEA 0183
  - Python
---

A PySide6 desktop GNSS client for monitoring multiple GNSS receiver modules over COM ports.

Developed during the internship at Shanghai Azimuth Data Technology.

<div align="center">
    <figure>
        <img src="/images/intern/azimuth/dashboard.png" alt="GNSS client dashboard">
            <figcaption><em>Fig: Multi-module dashboard</em></figcaption>
    </figure>
</div>

&nbsp;

<div align="center">
    <figure>
        <img src="/images/intern/azimuth/detail.png" alt="GNSS module detail view">
            <figcaption><em>Fig: Per-module detail view with sky plot, PVT, observations, satellite status, and position deviation</em></figcaption>
    </figure>
</div>

&nbsp;

## Overview

The client connects automatically to attached GNSS modules and keeps a separate serial worker per COM port feeding a shared device manager and protocol processor. Each module gets its own dashboard tile and a detail page with live charts, while the data model collects satellite visibility, observations, PVT fixes, and receiver status in one place.

## Features

- **Multi-COM acquisition:** a dedicated serial worker per port feeds a shared device manager and protocol processor, so modules can stream concurrently without blocking the UI.
- **Protocol parsing:** concurrent NMEA 0183 and RTCM 3.3 parsing, with proprietary message templates and multi-frequency satellite state (all frequencies are included in sky-plot and solution handling, with CN0 taken from the latest received frequency).
- **Per-module views:** sky plot, PVT summary, raw observation values, satellite status, and position-deviation scatter plots powered by PySide6 and pyqtgraph.
- **Baseline setup:** set a reference latitude and longitude from the module detail page for deviation plots.
- **Data logging and export:** choose message types to log per module ID and date under `logs/<module>/<date>/`, save all charts as PNG snapshots, and copy complete module logs to a chosen folder.

## Architecture

```text
core/      data model, serial worker, protocol processor, device manager, logger
parsers/   NMEA 0183, RTCM 3.3, proprietary protocol templates
ui/        main window, dashboard, module detail, sky plot / PVT / obs / status / position widgets
utils/     NMEA and RTCM mappings, Haversine position helpers
```

The client targets Python 3.12 with PySide6 and pyqtgraph, and includes a small test window to verify the GUI/pyqtgraph setup before launch.
