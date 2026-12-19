# CoastGuard – Coastal Monitoring Module

## 1. Introduction

CoastGuard is the coastal environmental monitoring component of Nasma Al-Khayr.

It explores how unusual fluorescence readings and acoustic activity could be used as indicators for further investigation of coastal environmental conditions.

The module is designed around the need for environmental awareness in coastal areas of Al Dhafra, UAE.

## 2. Objectives

- Demonstrate fluorescence-based anomaly monitoring.
- Demonstrate unusual acoustic activity monitoring.
- Present simulated coastal monitoring scenarios.
- Generate conditional alerts for unusual indicator values.
- Explore the potential for future sensor-based coastal monitoring.

## 3. Parameters Monitored

| Parameter | Purpose |
|---|---|
| Fluorescence indicator | Demonstrates potential unusual fluorescence signals in water-monitoring scenarios |
| Acoustic activity | Demonstrates unusual engine-like acoustic activity patterns |

These indicators are used for demonstration and do not independently identify pollution sources or specific vessels.

## 4. Software Implementation

The CoastGuard dashboard includes interactive simulation controls for:

- Normal coastal conditions.
- Elevated fluorescence scenarios.
- Unusual acoustic activity scenarios.
- Conditional environmental alerts.

The dashboard displays illustrative readings and allows users to explore how the monitoring interface responds to different scenarios.

## 5. Proposed Hardware

Potential future hardware components include:

- ESP32 development board.
- Suitable fluorescence sensing equipment.
- Waterproof acoustic monitoring equipment or microphone.
- Appropriate power supply.
- Waterproof enclosure and connecting components.

The ESP32 development board and basic prototyping equipment are available. The proposed coastal sensors have not yet been integrated or validated.

## 6. Proposed Working Principle

1. A suitable fluorescence sensor would collect water-monitoring signals.
2. An acoustic monitoring device would collect sound data.
3. The ESP32 or an appropriate processing unit would receive the sensor information.
4. The monitoring application would display relevant indicators.
5. Unusual patterns could generate alerts for human investigation.

The exact sensor selection, signal-processing method and deployment arrangement require further research and testing.

## 7. Important Technical Limitations

- Fluorescence anomalies do not automatically confirm an oil spill.
- Acoustic activity does not independently identify a boat.
- Environmental conditions may influence sensor readings.
- No validated real-world coastal measurements have been collected by the current prototype.
- Actual coastal deployment and sensor validation remain future work.

## 8. Future Development

- Research and select appropriate fluorescence sensing equipment.
- Investigate acoustic signal-processing methods.
- Integrate and test the proposed sensors.
- Collect reference measurements.
- Evaluate false alerts and environmental interference.
- Conduct controlled coastal testing.
- Explore collaboration with relevant environmental organisations.

**Module:** CoastGuard  
**Project:** Nasma Al-Khayr  
**Team:** NXTGEN
